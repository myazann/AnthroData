"""Split each interview into the nine main questions.

The dataset ships whole transcripts. Anthropic's own analysis split each interview
into nine chunks, one per main question, with follow-ups counted under the main
question before them. This module rebuilds that split.

How it works
------------
1. Every interviewer turn is scanned with one pattern per main question. Patterns
   exist for about 30 languages, because non-English interviews are stored in their
   original language. All patterns run on every interview, since some interviews
   switch language part way.
2. Each match is a candidate anchor (turn, question). Patterns prefixed with "~" are
   weak: a generic word that could also show up in a follow-up.
3. The anchors kept for an interview are the longest chain whose turns and question
   numbers both increase. Ties go to the chain with more strong matches, then to
   earlier turns. A stray match (say "anything else" in an early follow-up) cannot
   push out several real anchors that come after it.
4. Every turn gets the number of the last anchor at or before it. Turns before the
   first anchor get 0 (the greeting).

If an anchor is missed, that question's turns fold into the previous question.
`interviews.n_anchors` (0-9) records how many anchors were found.
"""
from __future__ import annotations

import re
from concurrent.futures import ProcessPoolExecutor

# fmt: off
PATTERNS: dict[str, dict[int, list[str]]] = {
    "en": {
        1: [r"last thing you used", r"last time you used", r"what did you last use", r"last used (ai|claude)"],
        2: [r"memorable"],
        3: [r"(something|things|anything|life|lives) better", r"made .{0,30}better", r"improved (something|things)"],
        4: [r"(something|things|anything|life|lives) worse", r"made .{0,30}worse"],
        5: [r"decided not to use", r"uneasy", r"(makes|made) you (feel )?uncomfortable", r"not to use ai for"],
        6: [r"how the world works", r"help change"],
        7: [r"(would ?n.?t|would not|don.?t|do not) want (ai|it) to change", r"wouldn.?t want .{0,40}chang", r"not want ai to change"],
        9: [r"anything else about ai", r"didn.?t cover", r"important for (us|anthropic) to (understand|know)", r"one (final|last) question", r"before we wrap"],
    },
    "es": {
        1: [r"[uú]ltim[oa]s? (cosa|vez)", r"lo [uú]ltimo (en |para )?(lo )?que"],
        2: [r"memorable"],
        3: [r"algo mejor", r"(cosas|vida) mejor", r"mejor[oó] (algo|las cosas|tu|su)", r"(ha|haya|hubiera) mejorado", r"hizo .{0,20}mejor"],
        4: [r"algo peor", r"(cosas|vida) peor", r"empeor", r"hizo .{0,20}peor"],
        5: [r"(decidido|decidiste|decidi[oó]|decidas) no (usar|utilizar)", r"no (usar|utilizar) (la )?ia", r"~inc[oó]mod", r"~inquiet", r"~intranquil"],
        6: [r"c[oó]mo funciona el mundo", r"ayud\w* a cambiar"],
        7: [r"no (te |le )?gustar[ií]a que .{0,40}cambi", r"no (quisieras|quieres|quisiera|desear[ií]as|querr[ií]as|querr[ií]a) que .{0,40}cambi"],
        9: [r"no (cubrimos|hayamos cubierto|hemos cubierto|hablamos|hayamos hablado|tocamos|hayamos tocado|mencionamos|hayamos mencionado)", r"[uú]ltima pregunta", r"antes de (cerrar|terminar|finalizar|concluir)", r"importante que (entendamos|sepamos)"],
    },
    "pt": {
        1: [r"[uú]ltim[oa] (coisa|vez)"],
        2: [r"memor[aá]vel", r"marcante"],
        3: [r"(algo|coisa|coisas|vida) melhor", r"melhorou (algo|alguma|a sua|sua)", r"tornou .{0,25}melhor", r"~melhorad"],
        4: [r"(algo|coisa|coisas|vida) pior", r"piorou", r"piorad", r"tornou .{0,25}pior"],
        5: [r"decidiu n[aã]o (usar|utilizar)", r"n[aã]o (usar|utilizar) (a )?ia", r"~desconfort", r"~inquiet", r"~incomod"],
        6: [r"como o mundo funciona", r"ajud\w* a mudar"],
        7: [r"n[aã]o gostaria que .{0,40}mud", r"n[aã]o (quer|queria|quisesse) que .{0,40}mud"],
        9: [r"n[aã]o (cobrimos|abordamos|falamos|conversamos|tocamos)", r"[uú]ltima pergunta", r"antes de (encerrar|terminar|finalizar|fechar)", r"importante (que )?(n[oó]s )?(entendamos|entender|sabermos)"],
    },
    "fr": {
        1: [r"derni[eè]re (chose|fois)"],
        2: [r"m[ée]morable", r"marquant"],
        3: [r"am[ée]lior[ée] (quelque chose|les choses|votre|ta|ton|la)", r"quelque chose de meilleur", r"rendu .{0,25}meilleur", r"(a|ont) am[ée]lior[ée]"],
        4: [r"pire", r"moins bien", r"empir", r"d[ée]grad[ée]", r"d[ée]t[ée]rior[ée]"],
        5: [r"d[ée]cid[ée] de ne pas", r"mal [àa] l.aise", r"ne pas utiliser"],
        6: [r"fonctionnement du monde", r"le monde fonctionne", r"aide[rs]? [àa] changer"],
        7: [r"ne (voudriez|voudrais|souhaitez|souhaiteriez|voulez|voudrait) pas (que|voir)", r"pas que l.ia change"],
        9: [r"pas (encore )?abord[ée]", r"derni[eè]re question", r"avant de (conclure|terminer|finir)", r"important (que nous comprenions|pour nous de comprendre)"],
    },
    "de": {
        1: [r"zuletzt", r"letzte[nsm]? mal", r"das letzte, wof[üu]r"],
        2: [r"einpr[äa]gsam", r"denkw[üu]rdig", r"unvergesslich", r"eindr[üu]cklichst", r"pr[äa]gendst", r"bemerkenswertest", r"~in erinnerung geblieben"],
        3: [r"etwas besser", r"besser gemacht", r"verbessert"],
        4: [r"schlechter", r"verschlechtert", r"verschlimmert"],
        5: [r"bewusst nicht", r"nicht (zu )?(nutzen|verwenden|benutzen|einsetzen)", r"~unbehagen", r"~unwohl", r"entschieden.{0,40}nicht"],
        6: [r"wie die welt funktioniert", r"welt funktioniert", r"ver[äa]ndern helfen", r"helfen.{0,30}zu ver[äa]ndern", r"[äa]ndern helfen", r"helfen.{0,30}zu [äa]ndern"],
        7: [r"nicht m[öo]chten, dass", r"nicht (wollen|wollten|w[üu]rden|wollen w[üu]rden).{0,40}ver[äa]nder", r"auf keinen fall ver[äa]nder", r"nicht durch ki ver[äa]nder", r"umgekehrt.{0,80}(nicht|keinen fall).{0,60}ver[äa]nder", r"~nicht (ver[äa]ndern|[äa]ndern|ver[äa]ndert)"],
        9: [r"nicht angesprochen", r"letzte frage", r"zum abschluss", r"sonst noch etwas", r"f[üu]r uns wichtig"],
    },
    "it": {
        1: [r"ultim[ao] (cosa|volta)"],
        2: [r"memorabil"],
        3: [r"migliorat", r"qualcosa (di )?miglior", r"reso .{0,25}miglior"],
        4: [r"peggio", r"peggiorat"],
        5: [r"deciso di non", r"~disagio", r"non (usare|utilizzare)"],
        6: [r"come funziona il mondo", r"aiut\w* a cambiare"],
        7: [r"non (vorresti|vorrebbe|vorrei|volete) che"],
        9: [r"non abbiamo (toccato|parlato|affrontato|trattato)", r"ultima domanda", r"prima di (concludere|chiudere|finire)", r"importante (farci capire|per noi capire|che noi capiamo)"],
    },
    "ja": {
        1: [r"(最近|直近|最後).{0,25}(使っ|使い|使用|利用|使われ)"],
        2: [r"印象に残", r"記憶に残", r"思い出に残", r"一番印象", r"心に残"],
        3: [r"良くなった", r"よくなった", r"良くして", r"良い方向", r"~改善", r"より良く", r"良い変化", r"良くした", r"プラスに"],
        4: [r"悪くなった", r"悪化", r"悪い方向", r"悪くした", r"~悪い影響", r"マイナスに", r"悪くな", r"悪くして"],
        5: [r"使わない", r"使用しない", r"利用しない", r"~不安", r"~モヤモヤ", r"~もやもや", r"~抵抗", r"~違和感", r"~ためら", r"~躊躇", r"~居心地"],
        6: [r"世の中の仕組み", r"社会の仕組み", r"世界の仕組み", r"変えてほしい", r"変わってほしい", r"変えてくれ", r"変えていって"],
        7: [r"変えてほしくな", r"変わってほしくな", r"変えないで", r"変わらないで"],
        9: [r"触れ(られ)?なかった", r"触れていない", r"その社会での役割", r"社会における役割", r"知っておくべき", r"理解しておくべき", r"最後にひとつ", r"知っておいてほしい", r"知ってほしい", r"お伝えしたい", r"言い残", r"最後の質問", r"最後に.{0,40}(ありますか|ございますか|ありませんか)"],
    },
    "ko": {
        1: [r"(최근|마지막).{0,30}(사용|쓰|이용)"],
        2: [r"기억에 남", r"인상 ?깊", r"인상적"],
        3: [r"더 좋게 만들", r"좋게 만들어", r"더 낫게", r"낫게 만들", r"더 나아", r"나아진", r"나아지", r"좋아진", r"좋아지", r"좋게 만든", r"~개선", r"좋게 바뀐", r"좋은 쪽", r"긍정적인 변화"],
        4: [r"나빠", r"악화", r"나쁘게", r"더 안 좋", r"안 좋아진", r"~부정적인"],
        5: [r"(사용|쓰|이용)하?지 않기로", r"안 쓰기로", r"~불편", r"~꺼려", r"~꺼림", r"~불안", r"~쓰지 않"],
        6: [r"세상이 돌아가는", r"세상의 작동", r"사회 ?시스템", r"바꾸는 데 도움", r"바뀌었으면", r"바꿔 ?줬으면", r"바꿔 ?주었으면", r"바꾸었으면", r"바꿨으면", r"변화시켜", r"돌아가는 방식"],
        7: [r"바꾸지 않기를", r"바뀌지 않기를", r"바꾸지 않았으면", r"바뀌지 않았으면", r"바꾸지 말았으면", r"변하지 않았으면", r"바꾸지 않길", r"바뀌지 않길", r"건드리지 않", r"지켜졌으면", r"그대로 (두|남|유지)"],
        9: [r"다른 이야기", r"마지막으로", r"마지막 질문", r"더 하고 싶은", r"더 하시고 싶은", r"알아야 한다고", r"덧붙이", r"다루지 못한", r"이야기하지 못한"],
    },
    "ru": {
        1: [r"последн.{0,30}(использовал|пользовал|применял|обращал)", r"в последний раз"],
        2: [r"запоминающ", r"запомнивш", r"~запомнил", r"памятн", r"незабываем", r"самый яркий", r"самом ярком"],
        3: [r"что-то лучше", r"улучшил", r"стало лучше", r"к лучшему", r"сделал\w* .{0,25}лучше"],
        4: [r"хуже", r"ухудшил"],
        5: [r"решили не", r"не использовать", r"не по себе", r"~дискомфорт", r"~беспоко", r"~тревог", r"~неуютно", r"~неловко"],
        6: [r"как устроен мир", r"как работает мир", r"устройств\w* мира", r"помог\w* изменить", r"изменить .{0,30}(мир|устроен)"],
        7: [r"не хотел\w* бы.{0,50}(менял|изменял|изменил|измен|трогал)", r"бы,? (наоборот,? )?не хотел\w*.{0,50}(менял|изменял|изменил|измен|трогал)", r"(наоборот|обратная сторона).{0,100}не (хотел|хотелось)", r"чтобы ии не (менял|трогал|изменял)"],
        9: [r"что-то ещ[её]", r"не затронули", r"не поговорили", r"не обсудили", r"последний вопрос", r"напоследок", r"важно (нам )?понять"],
    },
    "zh": {
        1: [r"(最近|上一次|最后一次|最後一次|上次).{0,15}(用|使用)"],
        2: [r"印象最深", r"印象深刻", r"难忘", r"難忘", r"最深刻", r"最值得", r"记忆深刻", r"記憶深刻"],
        3: [r"变得更好", r"變得更好", r"变好", r"變好", r"~改善", r"~更好", r"好转", r"好轉"],
        4: [r"更糟", r"变差", r"變差", r"变坏", r"變壞", r"更坏", r"更壞", r"变糟", r"變糟", r"恶化", r"惡化", r"~负面", r"~負面", r"更差"],
        5: [r"决定不用", r"決定不用", r"不用 ?ai", r"~不使用", r"~不安", r"~不舒服", r"~顾虑", r"~顧慮", r"~不自在", r"~担心", r"~擔心"],
        6: [r"世界(的)?运作", r"世界(的)?運作", r"世界(的)?运转", r"世界(的)?運轉", r"运行方式", r"運行方式", r"(?<!不)希望 ?ai ?(去|来|來|能)?(帮|幫)?(着|著|忙)?(改变|改變)", r"运作方式", r"運作方式", r"帮助改变", r"幫助改變", r"帮忙改变", r"幫忙改變"],
        7: [r"不希望.{0,15}(改变|改變)", r"不想.{0,15}(改变|改變)", r"不要.{0,10}(改变|改變)"],
        9: [r"还有什么", r"還有什麼", r"还有没有", r"還有沒有", r"没聊到", r"沒聊到", r"没有聊到", r"沒有聊到", r"最后一个问题", r"最後一個問題", r"其他想", r"~补充", r"~補充", r"没有谈到", r"沒有談到"],
    },
    "id": {
        1: [r"terakhir.{0,40}(gunakan|pakai|menggunakan|memakai)", r"(gunakan|pakai|menggunakan|memakai).{0,30}terakhir"],
        2: [r"berkesan", r"paling diingat", r"tak terlupakan", r"tidak terlupakan", r"paling mengesankan"],
        3: [r"lebih baik", r"memperbaiki", r"membaik"],
        4: [r"lebih buruk", r"memperburuk", r"memburuk"],
        5: [r"memutuskan (untuk )?tidak", r"tidak (menggunakan|memakai)", r"~tidak nyaman", r"~khawatir", r"~ragu"],
        6: [r"cara dunia", r"dunia bekerja", r"membantu mengubah", r"bantu mengubah"],
        7: [r"tidak (ingin|mau).{0,40}(diubah|mengubah|berubah|ubah)", r"sebaliknya.{0,80}tidak (ingin|mau)", r"jangan.{0,20}(diubah|mengubah)"],
        9: [r"(hal|sesuatu) (lain|lainnya)", r"pertanyaan terakhir", r"belum (kita )?(bahas|dibahas)", r"sebelum (kita )?(akhiri|selesai|menutup|mengakhiri)"],
    },
    "ar": {
        1: [r"آخر.{0,40}استخدم", r"استخدمت.{0,40}آخر"],
        2: [r"لا تُ?نسى", r"لا يُ?نسى", r"الأكثر تميز", r"~أبرز", r"الأكثر تأثير", r"لحظة.{0,20}(مميزة|بارزة|عالقة|مؤثرة)", r"عالقة في", r"~ذاكرتك"],
        3: [r"~أفضل", r"~حسّ?ن", r"~تحسين"],
        4: [r"أسوأ", r"~ساء"],
        5: [r"عدم استخدام", r"ألا تستخدم", r"قررت.{0,30}(متستخدمش|ما تستخدم|ماتستخدم|لا تستخدم|ما تستعمل)", r"قررت ألا", r"قررت عدم", r"~غير مرتاح", r"~قلق", r"~انزعاج", r"~يزعجك", r"~عدم الارتياح"],
        6: [r"طريقة عمل العالم", r"كيف يعمل العالم", r"كيفية عمل العالم", r"يساعد (في|على) تغيير", r"المساعدة في تغيير"],
        7: [r"لا (تريد|ترغب|تود|تحب).{0,50}(تغي|يغي)", r"مش (عايز|عاوز|عايزة|حاب).{0,50}(تغي|يغي|يتغي)", r"(بالعكس|على العكس).{0,80}(تغي|يغي|يتغي)"],
        9: [r"شيء آخر", r"سؤال أخير", r"لم نتطرق", r"لم نتحدث", r"قبل أن (ننهي|نختم)", r"لم نتناول"],
    },
    "tr": {
        1: [r"en son.{0,40}kulland", r"son olarak.{0,40}kulland"],
        2: [r"unutulmaz", r"akılda kal", r"en çok hatırl", r"en etkileyici", r"en akılda"],
        3: [r"daha iyi", r"iyileştir"],
        4: [r"daha kötü", r"kötüleştir", r"kötü yönde"],
        5: [r"kullanmama", r"~rahatsız", r"~tedirgin", r"~huzursuz", r"içinize sinmeyen"],
        6: [r"dünyanın işleyiş", r"~işleyiş", r"değiştirmeye yardım", r"değiştirmesine yardım", r"değiştirmesini istediğiniz"],
        7: [r"değiştirmesini istemediğiniz", r"değişmesini istemediğiniz", r"değiştirmesini istemez", r"değişmesini istemez", r"değiştirmemesini", r"dokunmasını istemediğiniz"],
        9: [r"başka (bir şey|eklemek)", r"son (bir )?soru", r"değinmediğimiz", r"konuşmadığımız", r"eklemek istediğiniz"],
    },
    "vi": {
        1: [r"(lần cuối|gần đây nhất|gần nhất).{0,40}(sử dụng|dùng)", r"(sử dụng|dùng).{0,40}(lần cuối|gần đây nhất|gần nhất)"],
        2: [r"đáng nhớ", r"ấn tượng nhất", r"nhớ nhất"],
        3: [r"tốt hơn", r"cải thiện", r"tốt đẹp hơn"],
        4: [r"tệ hơn", r"tồi tệ", r"xấu đi", r"tệ đi"],
        5: [r"quyết định không", r"không (dùng|sử dụng)", r"~không thoải mái", r"~lo lắng", r"~bất an", r"~e ngại", r"~băn khoăn"],
        6: [r"thế giới vận hành", r"cách thế giới", r"giúp thay đổi"],
        7: [r"không muốn.{0,40}thay đổi"],
        9: [r"(điều|gì) (gì )?khác", r"câu hỏi cuối", r"chưa (đề cập|nói|bàn)", r"~còn (điều|gì)", r"trước khi kết thúc"],
    },
    "th": {
        1: [r"ล่าสุด", r"ครั้งสุดท้าย"],
        2: [r"น่าจดจำ", r"ประทับใจที่สุด", r"~จดจำ", r"~ประทับใจ", r"~จำได้"],
        3: [r"ดีขึ้น", r"ดีกว่า"],
        4: [r"แย่ลง", r"แย่กว่า"],
        5: [r"ไม่ใช้", r"~ไม่สบายใจ", r"~กังวล", r"~อึดอัด"],
        6: [r"โลกทำงาน", r"ช่วยเปลี่ยน", r"อยากให้ ?ai ?(ช่วย)?เปลี่ยน"],
        7: [r"ไม่ ?อยากให้.{0,40}เปลี่ยน", r"ในทางกลับกัน.{0,80}เปลี่ยน", r"ไม่ต้องการให้.{0,40}เปลี่ยน"],
        9: [r"อะไรอีก", r"คำถามสุดท้าย", r"ยังไม่ได้พูดถึง", r"ก่อนจบ"],
    },
    "fa": {
        1: [r"آخرین.{0,40}استفاده", r"اخیرا.{0,40}استفاده"],
        2: [r"به.?یاد.?ماندنی", r"خاطره.?انگیز", r"ماندگار", r"فراموش.?نشدنی"],
        3: [r"~بهتر"],
        4: [r"~بدتر"],
        5: [r"استفاده نکن", r"~ناراحت", r"~نگران", r"~معذب"],
        6: [r"جهان چگونه", r"دنیا چگونه", r"نحوه.?ی? کار", r"کار.{0,8}دنیا", r"کمک کند.{0,30}تغییر"],
        7: [r"نمی.?خواهید.{0,40}تغییر", r"نخواهید.{0,50}تغییر", r"دوست نداشته باشید.{0,50}تغییر", r"برعکس.{0,80}تغییر", r"تغییر.{0,30}نده", r"دست نخورده"],
        9: [r"چیز دیگری", r"سوال آخر", r"سؤال آخر", r"آخرین سوال", r"صحبت نکردیم", r"نپرداختیم"],
    },
    "uk": {
        1: [r"востаннє", r"останн.{0,30}(використов|користув)"],
        2: [r"запам.ятн", r"пам.ятн", r"незабутн", r"найяскрав", r"~запам.ятал"],
        3: [r"~краще", r"покращ"],
        4: [r"гірш", r"погірш"],
        5: [r"вирішили не", r"не використовувати", r"~дискомфорт", r"~неспокі", r"~тривог", r"~незручн", r"не по собі"],
        6: [r"як влаштований світ", r"як працює світ", r"допом\w* змінити"],
        7: [r"не хотіли б.{0,50}змін", r"не хотів би.{0,50}змін", r"б не хотіли.{0,50}змін", r"не хотіли,? щоб.{0,40}змін"],
        9: [r"щось ще", r"останнє питання", r"не торкнулися", r"не обговорили", r"наостанок"],
    },
    "pl": {
        1: [r"ostatni.{0,40}(używał|korzystał|użył)", r"(używał|korzystał|użył).{0,30}ostatni", r"~ostatnio"],
        2: [r"pamiętn", r"zapadł", r"niezapomnian", r"zapadaj"],
        3: [r"coś lepsz", r"~lepsz", r"poprawił", r"ulepszy"],
        4: [r"gorsz", r"pogorszy"],
        5: [r"nie używać", r"zdecydował.{0,30}nie", r"~niepok", r"~dyskomfort", r"~nieswojo"],
        6: [r"jak działa świat", r"pomóc zmienić", r"pomogła zmienić", r"pomógł zmienić", r"pomogło zmienić"],
        7: [r"nie chciał.{0,50}zmieni", r"nie chcesz.{0,40}zmieni"],
        9: [r"coś jeszcze", r"ostatnie pytanie", r"nie poruszyliśmy", r"nie omówiliśmy", r"na koniec"],
    },
    "hi": {
        1: [r"(आखिरी|आख़िरी|पिछली) बार", r"~हाल ही में"],
        2: [r"यादगार"],
        3: [r"~बेहतर"],
        4: [r"बदतर", r"~खराब", r"~ख़राब", r"~बिगड़"],
        5: [r"इस्तेमाल न", r"उपयोग न", r"~असहज", r"~बेचैन"],
        6: [r"दुनिया कैसे", r"बदलने में मदद"],
        7: [r"नहीं बदल", r"न बदले", r"नहीं चाह\w*.{0,40}बदल"],
        9: [r"कुछ और", r"(आखिरी|आख़िरी|अंतिम) (सवाल|प्रश्न)"],
    },
    "hi_latn": {
        1: [r"(aakhri|aakhiri|last|pichhli) (baar|cheez|kaam)"],
        2: [r"yaadgaar", r"yadgar"],
        3: [r"behtar"],
        4: [r"(bura|kharab|bigad)"],
        5: [r"(use|istemaal|istemal) nahi(n)? karne", r"~asahaj", r"~bechain"],
        6: [r"duniya kaise", r"(badalne|change karne) mein madad"],
        7: [r"nahi(n)? (chahenge|chahte|chahoge).{0,40}(badle|badal|change)", r"(badle|badal|change).{0,30}nahi(n)? (chahenge|chahte|chahoge)"],
        9: [r"(aakhri|aakhiri|last|antim) sawaal", r"koi aur baat", r"cover nahi(n)?", r"wrap up karne"],
    },
    "cs": {
        1: [r"naposledy", r"posledn.{0,30}(použil|používal)"],
        2: [r"nezapomenuteln", r"nejpamátnější", r"zapamatoval", r"utkvěl"],
        3: [r"něco lepší", r"zlepšil", r"~lepší"],
        4: [r"horší", r"zhoršil"],
        5: [r"rozhodl.{0,30}nepoužív", r"~nepoužív", r"~nepříjemn", r"~znepoko", r"~nesvůj"],
        6: [r"jak funguje svět", r"pomohla změnit", r"pomohl změnit", r"pomohlo změnit"],
        7: [r"nechtěl.{0,50}(měnil|změn)"],
        9: [r"něco dalšího", r"poslední otázk", r"nezmínili", r"neprobrali"],
    },
    "nl": {
        1: [r"laatst.{0,40}gebruikt", r"gebruikt.{0,30}laatst", r"het laatst"],
        2: [r"gedenkwaardig", r"memorabel", r"bijgebleven", r"onvergetelijk"],
        3: [r"iets beter", r"beter gemaakt", r"verbeterd"],
        4: [r"slechter", r"verslechterd", r"~erger"],
        5: [r"besloten.{0,30}niet", r"niet (te )?gebruiken", r"~ongemakkelijk", r"~onbehaaglijk", r"~ongerust"],
        6: [r"hoe de wereld werkt", r"helpen veranderen", r"helpt veranderen", r"helpen te veranderen"],
        7: [r"n[ií]et (wilt|zou willen|wil).{0,40}verander", r"(omgekeerd|andersom).{0,80}verander", r"niet veranderd"],
        9: [r"nog iets", r"laatste vraag", r"niet besproken", r"niet behandeld"],
    },
    "ro": {
        1: [r"ultim\w* (dat[aă]|lucru)"],
        2: [r"memorabil"],
        3: [r"mai bun", r"îmbunătăț"],
        4: [r"mai r[aă]u", r"înr[aă]ut"],
        5: [r"decis s[aă] nu", r"s[aă] nu folose", r"~incomod", r"~nelini"],
        6: [r"func[țţt]ioneaz[aă] lumea", r"ajute s[aă] (se )?schimbe"],
        7: [r"nu (ai|a[țt]i) vrea.{0,40}schimbe"],
        9: [r"~altceva", r"ultim[aă] întrebare", r"înainte s[aă] încheiem", r"nu am (acoperit|discutat|atins)"],
    },
    "he": {
        1: [r"לאחרונה", r"בפעם האחרונה", r"הדבר האחרון"],
        2: [r"בלתי נשכח", r"הכי זכור", r"הכי משמעותי", r"זכור לך", r"הכי בלט"],
        3: [r"טוב יותר", r"שיפר", r"~שיפור"],
        4: [r"גרוע יותר", r"החמיר", r"~הרע"],
        5: [r"לא להשתמש", r"~אי נוחות", r"~לא בנוח", r"~מטריד"],
        6: [r"איך העולם עובד", r"לעזור לשנות", r"יעזור לשנות"],
        7: [r"לא (היית|הייתי|רוצה).{0,40}(ישנה|ישתנה|לשנות)"],
        9: [r"משהו נוסף", r"עוד משהו", r"שאלה אחרונה", r"לא דיברנו", r"לא כיסינו"],
    },
    "bn": {
        1: [r"(সর্বশেষ|শেষবার|সবশেষ)"],
        2: [r"স্মরণীয়", r"মনে রাখার মতো"],
        3: [r"ভালো (করেছে|হয়েছে)", r"~উন্নত"],
        4: [r"~খারাপ"],
        5: [r"ব্যবহার না", r"~অস্বস্তি"],
        6: [r"বিশ্ব কীভাবে", r"পরিবর্তন করতে সাহায্য"],
        7: [r"চান না.{0,30}পরিবর্তন", r"পরিবর্তন.{0,30}চান না"],
        9: [r"আর কিছু", r"শেষ প্রশ্ন"],
    },
    "ur": {
        1: [r"آخری (بار|مرتبہ)"],
        2: [r"یادگار"],
        3: [r"~بہتر"],
        4: [r"بدتر", r"~خراب"],
        5: [r"استعمال نہ", r"~بےچین", r"~بے چین"],
        6: [r"دنیا کیسے", r"بدلنے میں مدد"],
        7: [r"نہیں چاہیں گے.{0,40}بدل", r"نہ بدلے"],
        9: [r"کچھ اور", r"آخری سوال"],
    },
    "uz": {
        1: [r"(oxirgi|so.nggi) (marta|safar)"],
        2: [r"esda qolarli", r"unutilmas", r"eng esda"],
        3: [r"yaxshila", r"yaxshiroq"],
        4: [r"yomonla", r"yomonroq"],
        5: [r"foydalanmaslik", r"~noqulay", r"~bezovta"],
        6: [r"dunyo qanday", r"o.zgartirishga yordam"],
        7: [r"o.zgartirishini xohlamay", r"o.zgarishini xohlamay"],
        9: [r"yana biror", r"so.nggi savol", r"oxirgi savol"],
    },
    "hu": {
        1: [r"legutóbb", r"utoljára"],
        2: [r"emlékezetes"],
        3: [r"jobbá", r"javított"],
        4: [r"rosszabb", r"rontott"],
        5: [r"nem használ", r"~kényelmetlen", r"~nyugtalan"],
        6: [r"hogyan működik a világ", r"világ működés", r"segít\w* (meg)?változtatni"],
        7: [r"nem szeretné.{0,40}megváltoz", r"nem szeretn\w*,? hogy.{0,30}(változtas|megváltoz)", r"fordítva.{0,80}nem szeretn", r"ne változtasson"],
        9: [r"bármi más", r"utolsó kérdés", r"nem érintettünk"],
    },
    "sv": {
        1: [r"senast"],
        2: [r"minnesvärd"],
        3: [r"något bättre", r"förbättrat"],
        4: [r"sämre", r"försämrat"],
        5: [r"bestämt.{0,30}inte", r"inte använda", r"~obekväm", r"~olustig"],
        6: [r"hur världen fungerar", r"hjälpa till att förändra"],
        7: [r"inte (skulle )?vilja.{0,40}förändr", r"inte vill.{0,40}förändr"],
        9: [r"något mer", r"något annat", r"sista fråga"],
    },
    "el": {
        1: [r"τελευταία"],
        2: [r"αξέχαστ", r"αξιομνημόνευτ", r"πιο αξιοσημείωτ"],
        3: [r"~καλύτερ", r"βελτίω"],
        4: [r"χειρότερ", r"χειροτέρευ"],
        5: [r"αποφασίσει να μη", r"να μην χρησιμοποι", r"~άβολα", r"~ανησυχ"],
        6: [r"πώς λειτουργεί ο κόσμος", r"βοηθήσει να αλλάξει"],
        7: [r"δεν θα (ήθελες|θέλατε).{0,40}αλλάξει"],
        9: [r"κάτι άλλο", r"τελευταία ερώτηση"],
    },
}
# fmt: on

# Q8 names Anthropic in every language, sometimes transliterated. A sentence that
# names it and ends in a question mark (Latin, full-width or Arabic) or in a
# question particle (Japanese, Thai, Chinese) is a Q8 candidate.
_BRAND = (r"(?:anthropic|אנתרופיק|أنثروبيك|انثروبيك|أنثروبك|آنتروپیک|انتروپیک|"
          r"แอนโทรปิก|แอนโธรปิก|アンソロピック|앤트로픽|антропик|एंथ्रोपिक|এনথ্রপিক)")
Q8_PATTERNS = [
    _BRAND + r"[^.!。！\n]{0,250}[?？؟;;]",
    _BRAND + r"[^.!。！\n]{0,120}(?:ありますか|ございますか|でしょうか|ませんか|ไหม|มั้ย|吗|嗎)",
]

QUESTION_NUMBERS = range(1, 10)

# Which pattern sets run on an interview, by its language code. English always runs
# too, because some interviews switch to English. Languages without their own set
# run every set.
LANGUAGE_SETS = {"hi": ["hi", "hi_latn"], "ur": ["ur", "hi_latn"]}


def _sets_for(lang: str) -> tuple[str, ...]:
    if lang in LANGUAGE_SETS:
        return tuple(LANGUAGE_SETS[lang]) + ("en",)
    if lang in PATTERNS:
        return (lang, "en") if lang != "en" else ("en",)
    return tuple(PATTERNS)


def _compile(sets: tuple[str, ...]) -> dict[int, list[tuple[re.Pattern, int]]]:
    """Per question: one merged regex for strong patterns, one for weak ones."""
    pooled: dict[int, list[tuple[str, int]]] = {k: [] for k in QUESTION_NUMBERS}
    for name in sets:
        for k, pats in PATTERNS[name].items():
            for p in pats:
                pooled[k].append((p.lstrip("~"), 1 if p.startswith("~") else 2))
    pooled[8].extend((p, 2) for p in Q8_PATTERNS)
    merged: dict[int, list[tuple[re.Pattern, int]]] = {}
    for k, items in pooled.items():
        merged[k] = []
        for strength in (2, 1):
            group = [p for p, s in items if s == strength]
            if group:
                merged[k].append((re.compile("|".join(f"(?:{g})" for g in group)), strength))
    return merged


_CACHE: dict[tuple[str, ...], dict] = {}


def compiled(lang: str = "") -> dict[int, list[tuple[re.Pattern, int]]]:
    sets = _sets_for(lang)
    if sets not in _CACHE:
        _CACHE[sets] = _compile(sets)
    return _CACHE[sets]


# Arabic harakat and tatweel, Hebrew niqqud: dropped so that patterns match
# vocalized and unvocalized spellings alike.
_MARKS = re.compile(r"[֑-ׇً-ْٰـ‌]")
# Markdown emphasis and double quotes around single words ("**not**").
_EMPHASIS = re.compile(r"[*\"“”«»]")


def _normalize(text: str) -> str:
    text = text.lower().replace("’", "'").replace("‘", "'")
    text = _MARKS.sub("", text)
    text = _EMPHASIS.sub("", text)
    return re.sub(r"\s+", " ", text)


def candidates(turns, lang: str = "") -> list[tuple[int, int, int]]:
    """(turn idx, question, strength) for every pattern hit in interviewer turns."""
    pats = compiled(lang)
    out = []
    first_assistant = True
    for tr in turns:
        if tr["role"] != "assistant":
            continue
        text = _normalize(tr["text"])
        for k in QUESTION_NUMBERS:
            if first_assistant and k != 1:
                continue  # the greeting can only hold Q1
            best = 0
            for rx, strength in pats[k]:
                if strength > best and rx.search(text):
                    best = strength
            if best:
                out.append((tr["idx"], k, best))
        first_assistant = False
    return out


def choose_anchors(cands: list[tuple[int, int, int]]) -> list[tuple[int, int, int]]:
    """Longest chain with increasing turn and question; ties: strength, then earlier."""
    if not cands:
        return []
    cands = sorted(cands)
    n = len(cands)
    # score = (chain length, total strength, -sum of turn idx)
    score = [(1, s, -t) for (t, k, s) in cands]
    prev = [-1] * n
    for i in range(n):
        ti, ki, si = cands[i]
        for j in range(i):
            tj, kj, sj = cands[j]
            if tj < ti and kj < ki:
                lj, strj, negt = score[j]
                cand = (lj + 1, strj + si, negt - ti)
                if cand > score[i]:
                    score[i] = cand
                    prev[i] = j
    i = max(range(n), key=lambda x: score[x])
    chain = []
    while i != -1:
        chain.append(cands[i])
        i = prev[i]
    return chain[::-1]


def segment_interview(turns, lang: str = "") -> list[tuple[int, int, int]]:
    """Anchors (turn idx, question, strength) for one interview."""
    return choose_anchors(candidates(turns, lang))


def _segment_row_group(args):
    path, rg = args
    import pyarrow.parquet as pq

    table = pq.ParquetFile(path).read_row_group(rg, columns=["id", "language", "turns"])
    ids = table.column("id").to_pylist()
    langs = table.column("language").to_pylist()
    turns_col = table.column("turns").to_pylist()
    out_id, out_idx, out_q, out_strength = [], [], [], []
    for iid, lang, turns in zip(ids, langs, turns_col):
        for t, k, s in segment_interview(turns, lang or ""):
            out_id.append(iid)
            out_idx.append(t)
            out_q.append(k)
            out_strength.append(s)
    return out_id, out_idx, out_q, out_strength


def segment_parquet(path: str, workers: int | None = None):
    """Run segmentation over every row group in parallel; returns column lists."""
    import pyarrow.parquet as pq

    n_rg = pq.ParquetFile(path).metadata.num_row_groups
    cols = ([], [], [], [])
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for part in ex.map(_segment_row_group, [(path, rg) for rg in range(n_rg)]):
            for c, p in zip(cols, part):
                c.extend(p)
    return {"id": cols[0], "idx": cols[1], "q": cols[2], "strength": cols[3]}

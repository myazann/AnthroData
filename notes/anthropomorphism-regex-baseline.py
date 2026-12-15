import duckdb
c=duckdb.connect('data/thoughts.duckdb',read_only=True)
N=c.execute("SELECT count(*) FROM interviews WHERE language='en'").fetchall()[0][0]
AI=r"(claude|chatgpt|chat gpt|gpt|gemini|copilot|grok|the ai|ai|it|he|she)"
U={
 'thanks interviewer (thank you/thanks)': r"\b(thank you|thanks)\b",
 'asks interviewer about itself (do/are/can you ...?)': r"\b(do you (feel|think|have|want|like|remember|enjoy|ever|get|experience|know)|are you (conscious|sentient|aware|alive|real|able|claude|an? ai|happy|ok)|how (do|are) you|what do you think|what about you|your (own )?(opinion|thoughts|experience|feelings))\b[^?]{0,120}\?",
 'addresses interviewer as the AI they use ("you, Claude" / "like you" / "talking to you")': r"\b(like you|you,? claude|claude,? you|(talking|speaking|chatting|working) (to|with) you|you (helped|told|said|gave|wrote|suggested|were|did) |you guys|your (training|creators?|developers?|makers?|constitution|model|weights))\b",
 'relational role (friend/companion/partner/colleague/therapist...)': r"\b(friend|buddy|companion|partner|colleague|co-?worker|collaborator|teammate|therapist|confidant|mentor|soulmate|girlfriend|boyfriend|lover|family member)s?\b",
 'gendered pronoun near an AI name (rough)': r"\b(claude|chatgpt|gpt|gemini|grok|copilot|the ai)\b[^.?!]{0,60}\b(he|she|him|her|his)\b|\b(he|she)\b[^.?!]{0,40}\b(claude|chatgpt|gemini|grok)\b",
 'mental/affective verb with AI subject': AI.replace('|it|he|she','')+r"\s+(really |truly |actually |genuinely |just |always |never |also )?(understands?|understood|cares?|cared|feels?|felt|knows|knew|listens?|listened|thinks|thought|wants|wanted|remembers?|remembered|loves?|believes?|decided|realized|noticed|tries|tried|lied|lies|refused|apologi[sz]ed|admitted|got (confused|frustrated|defensive))\b",
 'explicit mind vocabulary (conscious/sentient/feelings/soul/alive/personality)': r"\b(conscious(ness)?|sentien(t|ce)|self-?aware(ness)?|feelings|emotions|soul|alive|personality|inner life|suffer(s|ing)?|being|entity|person(hood)?)\b",
 'denial / distancing (just a tool/program/machine; not a person)': r"\b(just|only|merely|simply|nothing more than) (a |an )?(tool|program|machine|computer|bot|chatbot|algorithm|software|llm|language model|autocomplete|calculator)\b|\b(it'?s|it is|ai is|you'?re|you are) not (a |an )?(real |actual )?(human|person|friend|conscious|sentient|alive)\b",
 'hedged attribution (as if / like it / almost like / feels like)': r"\b(as if|as though|almost like|feels? like|felt like|seems? like|seemed like|like (it|he|she|claude) (was|is|were|actually|really|genuinely))\b[^.?!]{0,60}\b(understand|understood|car(e|ed|es)|person|human|friend|someone|somebody|feel|felt|knew|know|listen|think|alive|real)\w*",
 'politeness toward AI reported (I say please/thank you to it)': r"\b(say|saying|said) (please|thank you|thanks|sorry)\b|\b(polite|rude|kind|nice|mean) (to|with|toward|towards) (it|him|her|claude|chatgpt|ai|the ai|them)\b|\b(thank|apologi[sz]e to) (it|him|her|claude|chatgpt|the ai)\b",
 'naming the AI (I call it/him/her; named it)': r"\b(call|called|named|nicknamed) (it|him|her|my (ai|claude|chatgpt|assistant))\b",
}
A={
 'first-person affect (I\'m sorry/glad/curious/struck/moved; I appreciate; I\'d love)': r"\bi('m| am) (so |really |truly |genuinely |very )?(sorry|glad|curious|struck|moved|touched|grateful|happy|sad|delighted|intrigued|fascinated|interested)\b|\bi (really |truly |genuinely )?(appreciate|love|enjoy(ed)?|feel|felt)\b|\bi'd love\b",
 'first-person cognition (I hear/see/understand/wonder/imagine/notice/think)': r"\bi (can |could )?(hear|see|understand|wonder|imagine|notice|think|sense|gather|get)\b",
 'empathy formula (that sounds/must have been + affect word)': r"\bthat (sounds|must (have been|be)|is|was) (really |so |incredibly |truly |genuinely |deeply |a )?(hard|difficult|painful|frustrating|unsettling|scary|heavy|tough|heartbreaking|upsetting|stressful|lonely|a lot|moving|touching|beautiful|wonderful|lovely)\b",
 'self-identifies as AI after turn 1': r"\b(i('m| am) (an? )?(ai|claude|artificial)|as an ai|i'?m not (a )?(human|person)|i don'?t (have|experience) (feelings|emotions|consciousness|a body|memor)|whether i (have|am|feel|experience)|my own (nature|experience|inner|consciousness|feelings))\b",
 'declines to share own view (here to listen / my role / not here to)': r"\b(i'?m here to (listen|hear|learn|understand)|my role (here )?is|not (here|my place) to|i('ll| will) (stay|keep|remain) (neutral|out)|rather than (share|give|offer) my|i can'?t (speak|share|weigh)|i don'?t want to (steer|influence|put))\b",
}
def run(pats, role, extra=''):
    for k,p in pats.items():
        r=c.execute(f"""SELECT count(DISTINCT t.id), count(*) FROM turns t JOIN interviews i USING(id)
            WHERE i.language='en' AND t.role='{role}' {extra} AND regexp_matches(lower(replace(t.text,'’','''')), ?)""",[p]).fetchall()[0]
        print(f"  {r[0]:>7,} {100*r[0]/N:5.1f}%  turns={r[1]:>8,}  {k}")
print(f"English interviews: {N:,}. Share = interviews with >=1 matching turn / all English interviews.")
print("PARTICIPANT turns"); run(U,'user')
print("INTERVIEWER turns (idx>1)"); run(A,'assistant','AND t.idx>1')

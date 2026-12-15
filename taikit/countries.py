"""Country names and regions for the two-letter codes in the dataset.

Regions follow the World Bank's seven groupings, which the dataset's own catch-all
codes (XD, XE, XG, XI) are named after. Overseas territories sit with their
geography (Réunion in Sub-Saharan Africa, Guadeloupe in Latin America, and so on).
"""

EAP, ECA, LAC, MENA, NAM, SAS, SSA = (
    "East Asia & Pacific",
    "Europe & Central Asia",
    "Latin America & Caribbean",
    "Middle East & North Africa",
    "North America",
    "South Asia",
    "Sub-Saharan Africa",
)

COUNTRIES: dict[str, tuple[str, str]] = {
    "AD": ("Andorra", ECA), "AE": ("United Arab Emirates", MENA), "AL": ("Albania", ECA),
    "AM": ("Armenia", ECA), "AO": ("Angola", SSA), "AR": ("Argentina", LAC),
    "AT": ("Austria", ECA), "AU": ("Australia", EAP), "AZ": ("Azerbaijan", ECA),
    "BA": ("Bosnia and Herzegovina", ECA), "BD": ("Bangladesh", SAS), "BE": ("Belgium", ECA),
    "BF": ("Burkina Faso", SSA), "BG": ("Bulgaria", ECA), "BH": ("Bahrain", MENA),
    "BI": ("Burundi", SSA), "BJ": ("Benin", SSA), "BO": ("Bolivia", LAC),
    "BR": ("Brazil", LAC), "BW": ("Botswana", SSA), "CA": ("Canada", NAM),
    "CD": ("DR Congo", SSA), "CG": ("Congo", SSA), "CH": ("Switzerland", ECA),
    "CI": ("Côte d'Ivoire", SSA), "CL": ("Chile", LAC), "CM": ("Cameroon", SSA),
    "CO": ("Colombia", LAC), "CR": ("Costa Rica", LAC), "CY": ("Cyprus", ECA),
    "CZ": ("Czechia", ECA), "DE": ("Germany", ECA), "DK": ("Denmark", ECA),
    "DO": ("Dominican Republic", LAC), "DZ": ("Algeria", MENA), "EC": ("Ecuador", LAC),
    "EE": ("Estonia", ECA), "EG": ("Egypt", MENA), "ES": ("Spain", ECA),
    "ET": ("Ethiopia", SSA), "FI": ("Finland", ECA), "FR": ("France", ECA),
    "GA": ("Gabon", SSA), "GB": ("United Kingdom", ECA), "GE": ("Georgia", ECA),
    "GH": ("Ghana", SSA), "GN": ("Guinea", SSA), "GP": ("Guadeloupe", LAC),
    "GR": ("Greece", ECA), "GT": ("Guatemala", LAC), "HN": ("Honduras", LAC),
    "HR": ("Croatia", ECA), "HT": ("Haiti", LAC), "HU": ("Hungary", ECA),
    "ID": ("Indonesia", EAP), "IE": ("Ireland", ECA), "IL": ("Israel", MENA),
    "IN": ("India", SAS), "IQ": ("Iraq", MENA), "IS": ("Iceland", ECA),
    "IT": ("Italy", ECA), "JM": ("Jamaica", LAC), "JO": ("Jordan", MENA),
    "JP": ("Japan", EAP), "KE": ("Kenya", SSA), "KG": ("Kyrgyzstan", ECA),
    "KH": ("Cambodia", EAP), "KR": ("South Korea", EAP), "KW": ("Kuwait", MENA),
    "KZ": ("Kazakhstan", ECA), "LA": ("Laos", EAP), "LB": ("Lebanon", MENA),
    "LK": ("Sri Lanka", SAS), "LR": ("Liberia", SSA), "LT": ("Lithuania", ECA),
    "LU": ("Luxembourg", ECA), "LV": ("Latvia", ECA), "LY": ("Libya", MENA),
    "MA": ("Morocco", MENA), "MD": ("Moldova", ECA), "ME": ("Montenegro", ECA),
    "MG": ("Madagascar", SSA), "MK": ("North Macedonia", ECA), "ML": ("Mali", SSA),
    "MN": ("Mongolia", EAP), "MQ": ("Martinique", LAC), "MR": ("Mauritania", SSA),
    "MT": ("Malta", MENA), "MU": ("Mauritius", SSA), "MV": ("Maldives", SAS),
    "MW": ("Malawi", SSA), "MX": ("Mexico", LAC), "MY": ("Malaysia", EAP),
    "MZ": ("Mozambique", SSA), "NA": ("Namibia", SSA), "NC": ("New Caledonia", EAP),
    "NE": ("Niger", SSA), "NG": ("Nigeria", SSA), "NI": ("Nicaragua", LAC),
    "NL": ("Netherlands", ECA), "NO": ("Norway", ECA), "NP": ("Nepal", SAS),
    "NZ": ("New Zealand", EAP), "OM": ("Oman", MENA), "PA": ("Panama", LAC),
    "PE": ("Peru", LAC), "PF": ("French Polynesia", EAP), "PG": ("Papua New Guinea", EAP),
    "PH": ("Philippines", EAP), "PK": ("Pakistan", SAS), "PL": ("Poland", ECA),
    "PR": ("Puerto Rico", LAC), "PS": ("Palestine", MENA), "PT": ("Portugal", ECA),
    "PY": ("Paraguay", LAC), "QA": ("Qatar", MENA), "RE": ("Réunion", SSA),
    "RO": ("Romania", ECA), "RS": ("Serbia", ECA), "RW": ("Rwanda", SSA),
    "SA": ("Saudi Arabia", MENA), "SD": ("Sudan", SSA), "SE": ("Sweden", ECA),
    "SG": ("Singapore", EAP), "SI": ("Slovenia", ECA), "SK": ("Slovakia", ECA),
    "SL": ("Sierra Leone", SSA), "SN": ("Senegal", SSA), "SO": ("Somalia", SSA),
    "SV": ("El Salvador", LAC), "TD": ("Chad", SSA), "TG": ("Togo", SSA),
    "TH": ("Thailand", EAP), "TJ": ("Tajikistan", ECA), "TN": ("Tunisia", MENA),
    "TR": ("Türkiye", ECA), "TT": ("Trinidad and Tobago", LAC), "TW": ("Taiwan", EAP),
    "TZ": ("Tanzania", SSA), "UA": ("Ukraine", ECA), "UG": ("Uganda", SSA),
    "US": ("United States", NAM), "UY": ("Uruguay", LAC), "UZ": ("Uzbekistan", ECA),
    "VN": ("Vietnam", EAP), "XK": ("Kosovo", ECA), "ZA": ("South Africa", SSA),
    "ZM": ("Zambia", SSA), "ZW": ("Zimbabwe", SSA),
    # Catch-all groups defined in the dataset README.
    "XD": ("Other Europe and Central Asia", ECA),
    "XE": ("Other Latin America and the Caribbean", LAC),
    "XG": ("Other Sub-Saharan Africa", SSA),
    "XI": ("Other East Asia and Pacific", EAP),
    "XZ": ("Other countries", "Other"),
    "": ("Not recorded", "Not recorded"),
}

LANGUAGES: dict[str, str] = {
    "en": "English", "es": "Spanish", "pt": "Portuguese", "ja": "Japanese", "fr": "French",
    "de": "German", "ko": "Korean", "it": "Italian", "ru": "Russian", "zh": "Chinese",
    "id": "Indonesian", "ar": "Arabic", "tr": "Turkish", "vi": "Vietnamese", "th": "Thai",
    "fa": "Persian", "uk": "Ukrainian", "pl": "Polish", "hi": "Hindi", "cs": "Czech",
    "nl": "Dutch", "ro": "Romanian", "he": "Hebrew", "bn": "Bengali", "ur": "Urdu",
    "uz": "Uzbek", "hu": "Hungarian", "sv": "Swedish", "el": "Greek", "sk": "Slovak",
    "bg": "Bulgarian", "sr": "Serbian", "da": "Danish", "no": "Norwegian", "fi": "Finnish",
    "ta": "Tamil", "hr": "Croatian", "mn": "Mongolian", "az": "Azerbaijani",
    "lt": "Lithuanian", "ca": "Catalan", "ka": "Georgian", "ms": "Malay", "mr": "Marathi",
    "lv": "Latvian", "ku": "Kurdish", "gu": "Gujarati", "si": "Sinhala", "kk": "Kazakh",
    "te": "Telugu", "sw": "Swahili", "sl": "Slovenian", "tl": "Tagalog", "my": "Burmese",
    "ne": "Nepali", "sq": "Albanian", "hy": "Armenian", "mk": "Macedonian",
    "ml": "Malayalam", "kn": "Kannada", "ht": "Haitian Creole", "et": "Estonian",
    "am": "Amharic", "bs": "Bosnian", "ha": "Hausa", "is": "Icelandic", "so": "Somali",
    "ps": "Pashto", "as": "Assamese", "km": "Khmer", "mg": "Malagasy", "om": "Oromo",
    "nn": "Norwegian Nynorsk", "eu": "Basque", "or": "Odia", "lo": "Lao", "st": "Sesotho",
    "rw": "Kinyarwanda", "bm": "Bambara", "gl": "Galician", "tg": "Tajik", "be": "Belarusian",
}


def country_rows():
    return [(code, name, region) for code, (name, region) in COUNTRIES.items()]


def language_rows():
    return list(LANGUAGES.items())

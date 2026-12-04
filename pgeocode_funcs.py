"""مولّد تلقائياً — مكتبة pgeocode لـ APL.

مكتبة pgeocode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pgeocode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PGEOCODE_FUNCS = {
    "بجيوكود_جيو_ديستانك": "pgeocode.GeoDistance",
    "بجيوكود_جيو_ديستانك_كويري_بوستال_كود": "pgeocode.GeoDistance.query_postal_code",
    "بجيوكود_نوميناتيم": "pgeocode.Nominatim",
    "بجيوكود_نوميناتيم_كويري_بوستال_كود": "pgeocode.Nominatim.query_postal_code",
    "بجيوكود_نوميناتيم_كويري_لوكاتيون": "pgeocode.Nominatim.query_location",
    "بجيوكود_هافيرسين_ديستانك": "pgeocode.haversine_distance",
}

PGEOCODE_CONSTS = {
    "بجيوكود_EARTH_راديوس": "pgeocode.EARTH_RADIUS",
    "بجيوكود_ستوراج_DIR": "pgeocode.STORAGE_DIR",
}

IMPORT_MODULES = ['pgeocode']
IMPORT_CHECK = r"(?<![\w.])(?:pgeocode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PGEOCODE_HELP = [
    "# pgeocode - مكتبة pgeocode للغة APL",
]

_PGEOCODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pgeocode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PGEOCODE_CONSTS:
        return PGEOCODE_CONSTS[word]
    if word in PGEOCODE_FUNCS:
        return PGEOCODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PGEOCODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PGEOCODE_TOKEN.sub(_pgeocode_replace, text)

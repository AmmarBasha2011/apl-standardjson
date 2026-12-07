"""مولّد تلقائياً — مكتبة standardjson لـ APL.

مكتبة standardjson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية standardjson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STANDARDJSON_FUNCS = {
    "ستانداردجسون_ينكودير_فونكس_ينكود_تاريخ": "standardjson.encoder_funcs.encode_date",
    "ستانداردجسون_ينكودير_فونكس_ينكود_تاريخ_ووقت": "standardjson.encoder_funcs.encode_datetime",
    "ستانداردجسون_ينكودير_فونكس_ينكود_ديسيمال": "standardjson.encoder_funcs.encode_decimal",
    "ستانداردجسون_ينكودير_فونكس_ينكود_وقت": "standardjson.encoder_funcs.encode_time",
    "ستانداردجسون_ينكوديرس_ستاندارد_JSON_ينكودير": "standardjson.encoders.StandardJSONEncoder",
    "ستانداردجسون_ينكوديرس_ستاندارد_JSON_ينكودير_افتراضي": "standardjson.encoders.StandardJSONEncoder.default",
}

STANDARDJSON_CONSTS = {
}

IMPORT_MODULES = ['standardjson', 'standardjson.encoder_funcs', 'standardjson.encoders']
IMPORT_CHECK = r"(?<![\w.])(?:standardjson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STANDARDJSON_HELP = [
    "# standardjson - مكتبة standardjson للغة APL",
]

_STANDARDJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _standardjson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STANDARDJSON_CONSTS:
        return STANDARDJSON_CONSTS[word]
    if word in STANDARDJSON_FUNCS:
        return STANDARDJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STANDARDJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STANDARDJSON_TOKEN.sub(_standardjson_replace, text)

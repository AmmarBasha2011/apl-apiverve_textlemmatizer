"""مولّد تلقائياً — مكتبة apiverve_textlemmatizer لـ APL.

مكتبة apiverve_textlemmatizer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apiverve_textlemmatizer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APIVERVE_TEXTLEMMATIZER_FUNCS = {
    "ابيفيرف_تيكستليماتيزير_ابي_كلينت_فاليداتيون_خطأ": "apiverve_textlemmatizer.apiClient.ValidationError",
    "ابيفيرف_تيكستليماتيزير_ابي_كلينت_ليماتيزير_API_كلينت": "apiverve_textlemmatizer.apiClient.LemmatizerAPIClient",
    "ابيفيرف_تيكستليماتيزير_ابي_كلينت_ليماتيزير_API_كلينت_أغلق": "apiverve_textlemmatizer.apiClient.LemmatizerAPIClient.close",
    "ابيفيرف_تيكستليماتيزير_ابي_كلينت_ليماتيزير_API_كلينت_خطأ": "apiverve_textlemmatizer.apiClient.LemmatizerAPIClientError",
    "ابيفيرف_تيكستليماتيزير_ابي_كلينت_ليماتيزير_API_كلينت_يكسيكوت": "apiverve_textlemmatizer.apiClient.LemmatizerAPIClient.execute",
    "ابيفيرف_تيكستليماتيزير_يكسيبتيونس_ليماتيزير_نص_ليماتيزير_API_خطأ": "apiverve_textlemmatizer.exceptions.LemmatizerTextLemmatizerAPIError",
}

APIVERVE_TEXTLEMMATIZER_CONSTS = {
}

IMPORT_MODULES = ['apiverve_textlemmatizer', 'apiverve_textlemmatizer.apiClient', 'apiverve_textlemmatizer.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:apiverve_textlemmatizer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APIVERVE_TEXTLEMMATIZER_HELP = [
    "# apiverve_textlemmatizer - مكتبة apiverve_textlemmatizer للغة APL",
]

_APIVERVE_TEXTLEMMATIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apiverve_textlemmatizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APIVERVE_TEXTLEMMATIZER_CONSTS:
        return APIVERVE_TEXTLEMMATIZER_CONSTS[word]
    if word in APIVERVE_TEXTLEMMATIZER_FUNCS:
        return APIVERVE_TEXTLEMMATIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APIVERVE_TEXTLEMMATIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APIVERVE_TEXTLEMMATIZER_TOKEN.sub(_apiverve_textlemmatizer_replace, text)

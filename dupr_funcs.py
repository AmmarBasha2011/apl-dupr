"""مولّد تلقائياً — مكتبة dupr لـ APL.

مكتبة dupr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dupr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DUPR_FUNCS = {
    "دوبر_DUPR": "dupr.DUPR",
    "دوبر_DUPR_جلب_بلير": "dupr.DUPR.get_player",
    "دوبر_DUPR_جلب_كلوب_ميمبيرس": "dupr.DUPR.get_club_members",
    "دوبر_DUPR_سيرتش_بليرس": "dupr.DUPR.search_players",
    "دوبر_اوث_دوبر_اوث": "dupr.auth.DuprAuth",
    "دوبر_اوث_دوبر_ريفريش_توكين": "dupr.auth.DuprRefreshToken",
    "دوبر_اوث_دوبر_يميل_باسورد": "dupr.auth.DuprEmailPassword",
    "دوبر_هتب_كلينت_دوبر_هتب_كلينت": "dupr.http_client.DuprHttpClient",
    "دوبر_هتب_كلينت_دوبر_هتب_كلينت_بوست": "dupr.http_client.DuprHttpClient.post",
    "دوبر_هتب_كلينت_دوبر_هتب_كلينت_جلب": "dupr.http_client.DuprHttpClient.get",
    "دوبر_هتب_كلينت_دوبر_هتب_كلينت_جلب_يكسبيري_تاريخ": "dupr.http_client.DuprHttpClient.get_expiry_date",
    "دوبر_هتب_كلينت_دوبر_هتب_كلينت_ريفريش_توكينس": "dupr.http_client.DuprHttpClient.refresh_tokens",
    "دوبر_يكسيبتيونس_دوبر_استثناء": "dupr.exceptions.DuprException",
    "دوبر_يكسيبتيونس_دوبر_هتب_استثناء": "dupr.exceptions.DuprHttpException",
}

DUPR_CONSTS = {
    "دوبر_هتب_كلينت_توكينس_PATH": "dupr.http_client.TOKENS_PATH",
    "دوبر_هتب_كلينت_دوبر_هتب_كلينت_API_HOST": "dupr.http_client.DuprHttpClient.API_HOST",
}

IMPORT_MODULES = ['dupr', 'dupr.auth', 'dupr.exceptions', 'dupr.http_client']
IMPORT_CHECK = r"(?<![\w.])(?:dupr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DUPR_HELP = [
    "# dupr - مكتبة dupr للغة APL",
]

_DUPR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dupr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DUPR_CONSTS:
        return DUPR_CONSTS[word]
    if word in DUPR_FUNCS:
        return DUPR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DUPR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DUPR_TOKEN.sub(_dupr_replace, text)

"""مولّد تلقائياً — مكتبة godrandom لـ APL.

مكتبة GodRandom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية GodRandom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GODRANDOM_FUNCS = {
    "جود_عشوائي_مين_عشوائي": "GodRandom.main.Random",
    "جود_عشوائي_مين_عشوائي_جلب_ابي_معلومات": "GodRandom.main.Random.get_api_info",
    "جود_عشوائي_مين_عشوائي_جلب_راندسترينج": "GodRandom.main.Random.get_randstring",
    "جود_عشوائي_مين_عشوائي_جلب_راندويد": "GodRandom.main.Random.get_randuuid",
    "جود_عشوائي_مين_عشوائي_جلب_رانديك": "GodRandom.main.Random.get_randdec",
    "جود_عشوائي_مين_عشوائي_جلب_راندينت": "GodRandom.main.Random.get_randint",
    "جود_عشوائي_مين_عشوائي_هيلو": "GodRandom.main.Random.hello",
}

GODRANDOM_CONSTS = {
}

IMPORT_MODULES = ['GodRandom', 'GodRandom.main']
IMPORT_CHECK = r"(?<![\w.])(?:GodRandom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GODRANDOM_HELP = [
    "# godrandom - مكتبة GodRandom للغة APL",
]

_GODRANDOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _godrandom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GODRANDOM_CONSTS:
        return GODRANDOM_CONSTS[word]
    if word in GODRANDOM_FUNCS:
        return GODRANDOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GODRANDOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GODRANDOM_TOKEN.sub(_godrandom_replace, text)

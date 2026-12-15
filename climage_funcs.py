"""مولّد تلقائياً — مكتبة climage لـ APL.

مكتبة climage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية climage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLIMAGE_FUNCS = {
    "كليماج_كليماج_بوبولات_كدتري": "climage.climage.populate_kdtree",
    "كليماج_كليماج_بيكسيل_مابينج": "climage.climage.PixelMapping",
    "كليماج_كليماج_جلب_انسي_بيكسيل": "climage.climage.get_ansi_pixel",
    "كليماج_كليماج_جلب_دوال_ونيكود_انسي_بيكسيلس": "climage.climage.get_dual_unicode_ansi_pixels",
    "كليماج_كليماج_جلب_ريسيت_كود": "climage.climage.get_reset_code",
    "كليماج_كليماج_كولور_أنواع": "climage.climage.color_types",
    "كليماج_كليماج_كونفيرت_بيكسيل_كولور": "climage.climage.convert_pixel_color",
}

CLIMAGE_CONSTS = {
}

IMPORT_MODULES = ['climage', 'climage.climage']
IMPORT_CHECK = r"(?<![\w.])(?:climage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLIMAGE_HELP = [
    "# climage - مكتبة climage للغة APL",
]

_CLIMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _climage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLIMAGE_CONSTS:
        return CLIMAGE_CONSTS[word]
    if word in CLIMAGE_FUNCS:
        return CLIMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLIMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLIMAGE_TOKEN.sub(_climage_replace, text)

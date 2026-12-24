"""مولّد تلقائياً — مكتبة adapktools لـ APL.

مكتبة adapktools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adapktools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAPKTOOLS_FUNCS = {
    "اد_اپك_تولز_تولس_اليجن": "adapktools.tools.align",
    "اد_اپك_تولز_تولس_اليجن_سيجن": "adapktools.tools.alignSign",
    "اد_اپك_تولز_تولس_جلب_ابك_معلومات": "adapktools.tools.getApkInfo",
    "اد_اپك_تولز_تولس_جلب_تمب_بروبيرتيس_ملف": "adapktools.tools.getTmpPropertiesFile",
    "اد_اپك_تولز_تولس_سيجن": "adapktools.tools.sign",
    "اد_اپك_تولز_تولس_ماك_اد_ابك": "adapktools.tools.makeAdApk",
}

ADAPKTOOLS_CONSTS = {
    "اد_اپك_تولز_TEMP_DIR": "adapktools.TEMP_DIR",
    "اد_اپك_تولز_تولس_TEMP_DIR": "adapktools.tools.TEMP_DIR",
}

IMPORT_MODULES = ['adapktools', 'adapktools.tools']
IMPORT_CHECK = r"(?<![\w.])(?:adapktools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAPKTOOLS_HELP = [
    "# adapktools - مكتبة adapktools للغة APL",
]

_ADAPKTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adapktools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAPKTOOLS_CONSTS:
        return ADAPKTOOLS_CONSTS[word]
    if word in ADAPKTOOLS_FUNCS:
        return ADAPKTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAPKTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAPKTOOLS_TOKEN.sub(_adapktools_replace, text)

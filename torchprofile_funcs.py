"""مولّد تلقائياً — مكتبة torchprofile لـ APL.

مكتبة torchprofile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية torchprofile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TORCHPROFILE_FUNCS = {
    "تورتشبروفيل_بروفيل_بروفيل_ماكس": "torchprofile.profile.profile_macs",
    "تورتشبروفيل_تراك_تراك": "torchprofile.trace.trace",
    "تورتشبروفيل_ير_جراف": "torchprofile.ir.Graph",
    "تورتشبروفيل_ير_فاريابل": "torchprofile.ir.Variable",
    "تورتشبروفيل_ير_نود": "torchprofile.ir.Node",
}

TORCHPROFILE_CONSTS = {
    "تورتشبروفيل_هاندليرس_TYPE_تشيكينج": "torchprofile.handlers.TYPE_CHECKING",
}

IMPORT_MODULES = ['torchprofile', 'torchprofile.handlers', 'torchprofile.ir', 'torchprofile.profile', 'torchprofile.trace']
IMPORT_CHECK = r"(?<![\w.])(?:torchprofile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TORCHPROFILE_HELP = [
    "# torchprofile - مكتبة torchprofile للغة APL",
]

_TORCHPROFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _torchprofile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TORCHPROFILE_CONSTS:
        return TORCHPROFILE_CONSTS[word]
    if word in TORCHPROFILE_FUNCS:
        return TORCHPROFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TORCHPROFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TORCHPROFILE_TOKEN.sub(_torchprofile_replace, text)

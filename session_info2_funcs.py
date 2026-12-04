"""مولّد تلقائياً — مكتبة session_info2 لـ APL.

مكتبة session_info2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية session_info2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SESSION_INFO2_FUNCS = {
    "سيسيون_معلومات_2_سيسيون_معلومات": "session_info2.SessionInfo",
    "سيسيون_معلومات_2_سيسيون_معلومات_2": "session_info2.session_info",
    "سيسيون_معلومات_2_سيسيون_معلومات_ديبس_ديستس": "session_info2.SessionInfo.deps_dists",
    "سيسيون_معلومات_2_سيسيون_معلومات_ديست_2_بكجس": "session_info2.SessionInfo.dist2pkgs",
    "سيسيون_معلومات_2_سيسيون_معلومات_فورمات": "session_info2.SessionInfo.format",
    "سيسيون_معلومات_2_سيسيون_معلومات_ويدجيت": "session_info2.SessionInfo.widget",
    "سيسيون_معلومات_2_سيسيون_معلومات_يمبورتيد_ديستس": "session_info2.SessionInfo.imported_dists",
    "سيسيون_معلومات_2_كلي_ارجس": "session_info2.cli.Args",
    "سيسيون_معلومات_2_كلي_ارجس_بارس": "session_info2.cli.Args.parse",
    "سيسيون_معلومات_2_كلي_ارجس_بارسير": "session_info2.cli.Args.parser",
    "سيسيون_معلومات_2_كلي_مين": "session_info2.cli.main",
}

SESSION_INFO2_CONSTS = {
    "سيسيون_معلومات_2_TYPE_تشيكينج": "session_info2.TYPE_CHECKING",
}

IMPORT_MODULES = ['session_info2', 'session_info2.cli']
IMPORT_CHECK = r"(?<![\w.])(?:session_info2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SESSION_INFO2_HELP = [
    "# session_info2 - مكتبة session_info2 للغة APL",
]

_SESSION_INFO2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _session_info2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SESSION_INFO2_CONSTS:
        return SESSION_INFO2_CONSTS[word]
    if word in SESSION_INFO2_FUNCS:
        return SESSION_INFO2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SESSION_INFO2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SESSION_INFO2_TOKEN.sub(_session_info2_replace, text)

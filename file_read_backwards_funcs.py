"""مولّد تلقائياً — مكتبة file_read_backwards لـ APL.

مكتبة file_read_backwards للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية file_read_backwards، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FILE_READ_BACKWARDS_FUNCS = {
    "ملف_اقرأ_باكواردس_بوفير_ورك_سباك_بوفير_ورك_سباك": "file_read_backwards.buffer_work_space.BufferWorkSpace",
    "ملف_اقرأ_باكواردس_بوفير_ورك_سباك_بوفير_ورك_سباك_أضف_إلى_بوفير": "file_read_backwards.buffer_work_space.BufferWorkSpace.add_to_buffer",
    "ملف_اقرأ_باكواردس_بوفير_ورك_سباك_بوفير_ورك_سباك_اقرأ_ونتيل_يلدابل": "file_read_backwards.buffer_work_space.BufferWorkSpace.read_until_yieldable",
    "ملف_اقرأ_باكواردس_بوفير_ورك_سباك_بوفير_ورك_سباك_ريتورن_سطر": "file_read_backwards.buffer_work_space.BufferWorkSpace.return_line",
    "ملف_اقرأ_باكواردس_بوفير_ورك_سباك_بوفير_ورك_سباك_يلدابل": "file_read_backwards.buffer_work_space.BufferWorkSpace.yieldable",
    "ملف_اقرأ_باكواردس_بوفير_ورك_سباك_بوفير_ورك_سباك_يملك_ريتورنيد_يفيري_سطر": "file_read_backwards.buffer_work_space.BufferWorkSpace.has_returned_every_line",
    "ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس": "file_read_backwards.file_read_backwards.FileReadBackwards",
    "ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_أغلق": "file_read_backwards.file_read_backwards.FileReadBackwards.close",
    "ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_ريدلين": "file_read_backwards.file_read_backwards.FileReadBackwards.readline",
    "ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_مكرر": "file_read_backwards.file_read_backwards.FileReadBackwardsIterator",
    "ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_مكرر_أغلق": "file_read_backwards.file_read_backwards.FileReadBackwardsIterator.close",
    "ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_ملف_اقرأ_باكواردس_مكرر_التالي": "file_read_backwards.file_read_backwards.FileReadBackwardsIterator.next",
}

FILE_READ_BACKWARDS_CONSTS = {
}

IMPORT_MODULES = ['file_read_backwards', 'file_read_backwards.buffer_work_space', 'file_read_backwards.file_read_backwards']
IMPORT_CHECK = r"(?<![\w.])(?:file_read_backwards)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FILE_READ_BACKWARDS_HELP = [
    "# file_read_backwards - مكتبة file_read_backwards للغة APL",
]

_FILE_READ_BACKWARDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _file_read_backwards_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FILE_READ_BACKWARDS_CONSTS:
        return FILE_READ_BACKWARDS_CONSTS[word]
    if word in FILE_READ_BACKWARDS_FUNCS:
        return FILE_READ_BACKWARDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FILE_READ_BACKWARDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FILE_READ_BACKWARDS_TOKEN.sub(_file_read_backwards_replace, text)

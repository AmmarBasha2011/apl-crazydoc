"""مولّد تلقائياً — مكتبة crazydoc لـ APL.

مكتبة crazydoc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crazydoc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRAZYDOC_FUNCS = {
    "كرازيدوك_بلوتس_كرازيدوك_سكيتشير": "crazydoc.plots.CrazydocSketcher",
    "كرازيدوك_بيوتولس_انوتات_ريكورد": "crazydoc.biotools.annotate_record",
    "كرازيدوك_بيوتولس_تسلسل_إلى_انوتاتيد_ريكورد": "crazydoc.biotools.sequence_to_annotated_record",
    "كرازيدوك_بيوتولس_تسلسل_إلى_ريكورد": "crazydoc.biotools.sequence_to_record",
    "كرازيدوك_بيوتولس_ريكوردس_إلى_جينبانك": "crazydoc.biotools.records_to_genbank",
    "كرازيدوك_بيوتولس_نص_هل_تسلسل": "crazydoc.biotools.string_is_sequence",
    "كرازيدوك_كرازيدوك_وريتيرس_اكتب_كرازيدوك": "crazydoc.crazydoc_writers.write_crazydoc",
    "كرازيدوك_كرازيدوك_وريتيرس_اكتب_كرازيسيق": "crazydoc.crazydoc_writers.write_crazyseq",
    "كرازيدوك_كرازيدوك_وريتيرس_ماك_جراوبس": "crazydoc.crazydoc_writers.make_groups",
    "كرازيدوك_وبسيرفيرس_بولد": "crazydoc.Observers.Bold",
    "كرازيدوك_وبسيرفيرس_بولد_يفالوات": "crazydoc.Observers.Bold.evaluate",
    "كرازيدوك_وبسيرفيرس_تشاراكتيرس_وبسيرفير": "crazydoc.Observers.CharactersObserver",
    "كرازيدوك_وبسيرفيرس_تشاراكتيرس_وبسيرفير_اجريجات_فيتوريس_فروم_رونس": "crazydoc.Observers.CharactersObserver.aggregate_features_from_runs",
    "كرازيدوك_وبسيرفيرس_ستيل_وبسيرفير": "crazydoc.Observers.StyleObserver",
    "كرازيدوك_وبسيرفيرس_ستيل_وبسيرفير_اجريجات_فيتوريس_فروم_رونس": "crazydoc.Observers.StyleObserver.aggregate_features_from_runs",
    "كرازيدوك_وبسيرفيرس_ستيل_وبسيرفير_بروسيس_ريكورد_فيتوريس": "crazydoc.Observers.StyleObserver.process_record_features",
    "كرازيدوك_وبسيرفيرس_ستيل_وبسيرفير_بروسيس_فيتور": "crazydoc.Observers.StyleObserver.process_feature",
    "كرازيدوك_وبسيرفيرس_ستيل_وبسيرفير_مسورد_رونس_إلى_ريكورد": "crazydoc.Observers.StyleObserver.msword_runs_to_record",
    "كرازيدوك_وبسيرفيرس_فونت_كولور": "crazydoc.Observers.FontColor",
    "كرازيدوك_وبسيرفيرس_فونت_كولور_يفالوات": "crazydoc.Observers.FontColor.evaluate",
    "كرازيدوك_وبسيرفيرس_كولور_وبسيرفير": "crazydoc.Observers.ColorObserver",
    "كرازيدوك_وبسيرفيرس_كولور_وبسيرفير_بروسيس_فيتور": "crazydoc.Observers.ColorObserver.process_feature",
    "كرازيدوك_وبسيرفيرس_لوير_كاس": "crazydoc.Observers.LowerCase",
    "كرازيدوك_وبسيرفيرس_لوير_كاس_يفالوات": "crazydoc.Observers.LowerCase.evaluate",
    "كرازيدوك_وبسيرفيرس_هيغليغت_كولور": "crazydoc.Observers.HighlightColor",
    "كرازيدوك_وبسيرفيرس_هيغليغت_كولور_يفالوات": "crazydoc.Observers.HighlightColor.evaluate",
    "كرازيدوك_وبسيرفيرس_وبير_كاس": "crazydoc.Observers.UpperCase",
    "كرازيدوك_وبسيرفيرس_وبير_كاس_يفالوات": "crazydoc.Observers.UpperCase.evaluate",
    "كرازيدوك_وبسيرفيرس_ونديرلين": "crazydoc.Observers.Underline",
    "كرازيدوك_وبسيرفيرس_ونديرلين_يفالوات": "crazydoc.Observers.Underline.evaluate",
    "كرازيدوك_وبسيرفيرس_يتاليك": "crazydoc.Observers.Italic",
    "كرازيدوك_وبسيرفيرس_يتاليك_يفالوات": "crazydoc.Observers.Italic.evaluate",
}

CRAZYDOC_CONSTS = {
}

IMPORT_MODULES = ['crazydoc', 'crazydoc.CrazydocParser', 'crazydoc.Observers', 'crazydoc.biotools', 'crazydoc.crazydoc_writers', 'crazydoc.plots']
IMPORT_CHECK = r"(?<![\w.])(?:crazydoc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRAZYDOC_HELP = [
    "# crazydoc - مكتبة crazydoc للغة APL",
]

_CRAZYDOC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crazydoc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRAZYDOC_CONSTS:
        return CRAZYDOC_CONSTS[word]
    if word in CRAZYDOC_FUNCS:
        return CRAZYDOC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRAZYDOC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRAZYDOC_TOKEN.sub(_crazydoc_replace, text)

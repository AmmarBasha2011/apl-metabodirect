"""مولّد تلقائياً — مكتبة metabodirect لـ APL.

مكتبة metabodirect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية metabodirect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

METABODIRECT_FUNCS = {
    "ميتابوديريكت_إنشاء_نيتوركس_جلب_ارجس": "metabodirect.create_networks.get_args",
    "ميتابوديريكت_إنشاء_نيتوركس_مين": "metabodirect.create_networks.main",
    "ميتابوديريكت_بريبروسيسينج_بيانات_فيلتيرينج": "metabodirect.preprocessing.data_filtering",
    "ميتابوديريكت_بريبروسيسينج_بيانات_نورماليزاتيون": "metabodirect.preprocessing.data_normalization",
    "ميتابوديريكت_بريبروسيسينج_ثيرمو_يدكس_اند_كلاسيس": "metabodirect.preprocessing.thermo_idx_and_classes",
    "ميتابوديريكت_بريبروسيسينج_جلب_سوماري": "metabodirect.preprocessing.get_summary",
    "ميتابوديريكت_بريبروسيسينج_جلب_سوماري_ينديسيس": "metabodirect.preprocessing.get_summary_indices",
    "ميتابوديريكت_بريبروسيسينج_جلب_قائمة_سامبليس": "metabodirect.preprocessing.get_list_samples",
    "ميتابوديريكت_بريبروسيسينج_جلب_ماتريكس": "metabodirect.preprocessing.get_matrix",
    "ميتابوديريكت_بريبروسيسينج_ريوردير_كولومنس": "metabodirect.preprocessing.reorder_columns",
    "ميتابوديريكت_بريبروسيسينج_صفّي_بيك_بريسينك": "metabodirect.preprocessing.filter_peak_presence",
    "ميتابوديريكت_بريبروسيسينج_صفّي_خطأ_بم": "metabodirect.preprocessing.filter_error_ppm",
    "ميتابوديريكت_بريبروسيسينج_صفّي_ك_13": "metabodirect.preprocessing.filter_c13",
    "ميتابوديريكت_بريبروسيسينج_صفّي_مز": "metabodirect.preprocessing.filter_mz",
    "ميتابوديريكت_بريبروسيسينج_عينة_فيلتيرينج": "metabodirect.preprocessing.sample_filtering",
    "ميتابوديريكت_بريبروسيسينج_كالكولات_راتيوس": "metabodirect.preprocessing.calculate_ratios",
    "ميتابوديريكت_بريبروسيسينج_كالكولات_سوماريس": "metabodirect.preprocessing.calculate_summaries",
    "ميتابوديريكت_بريبروسيسينج_كالكولات_كلاسيس": "metabodirect.preprocessing.calculate_classes",
    "ميتابوديريكت_بريبروسيسينج_ماك_ديريكتوريس": "metabodirect.preprocessing.make_directories",
    "ميتابوديريكت_بريبروسيسينج_موليكولار_فورمولا": "metabodirect.preprocessing.molecular_formula",
    "ميتابوديريكت_ترانسفورماتيونس_إنشاء_سيتوسكاب_نيتورك": "metabodirect.transformations.create_cytoscape_network",
    "ميتابوديريكت_ترانسفورماتيونس_جلب_مفاتيح": "metabodirect.transformations.get_keys",
    "ميتابوديريكت_ترانسفورماتيونس_جلب_نود_تابل": "metabodirect.transformations.get_node_table",
    "ميتابوديريكت_ترانسفورماتيونس_سوماريز_ترانسفورماتيونس": "metabodirect.transformations.summarize_transformations",
    "ميتابوديريكت_ترانسفورماتيونس_كالكولات_ترانسفورماتيونس": "metabodirect.transformations.calculate_transformations",
    "ميتابوديريكت_تيست_نورماليزاتيون_اكتب_ر_سكريبت": "metabodirect.test_normalization.write_r_script",
    "ميتابوديريكت_تيست_نورماليزاتيون_جلب_ارجس": "metabodirect.test_normalization.get_args",
    "ميتابوديريكت_تيست_نورماليزاتيون_شغّل_ر": "metabodirect.test_normalization.run_r",
    "ميتابوديريكت_تيست_نورماليزاتيون_عينة_فيلتيرينج": "metabodirect.test_normalization.sample_filtering",
    "ميتابوديريكت_تيست_نورماليزاتيون_مين": "metabodirect.test_normalization.main",
    "ميتابوديريكت_جلب_ارجس_جلب_ارجس": "metabodirect.get_args.get_args",
    "ميتابوديريكت_دياجنوستيكس_بيكس_بير_عينة": "metabodirect.diagnostics.peaks_per_sample",
    "ميتابوديريكت_دياجنوستيكس_خطأ_بير_جمّع": "metabodirect.diagnostics.error_per_group",
    "ميتابوديريكت_دياجنوستيكس_فورمولا_بير_عينة": "metabodirect.diagnostics.formula_per_sample",
    "ميتابوديريكت_ر_كونترول_اكتب_ر_سكريبت": "metabodirect.r_control.write_r_script",
    "ميتابوديريكت_ر_كونترول_شغّل_ر": "metabodirect.r_control.run_r",
}

METABODIRECT_CONSTS = {
}

IMPORT_MODULES = ['metabodirect', 'metabodirect.create_networks', 'metabodirect.diagnostics', 'metabodirect.get_args', 'metabodirect.preprocessing', 'metabodirect.r_control', 'metabodirect.test_normalization', 'metabodirect.transformations']
IMPORT_CHECK = r"(?<![\w.])(?:metabodirect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

METABODIRECT_HELP = [
    "# metabodirect - مكتبة metabodirect للغة APL",
]

_METABODIRECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _metabodirect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in METABODIRECT_CONSTS:
        return METABODIRECT_CONSTS[word]
    if word in METABODIRECT_FUNCS:
        return METABODIRECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def METABODIRECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _METABODIRECT_TOKEN.sub(_metabodirect_replace, text)

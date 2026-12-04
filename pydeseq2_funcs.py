"""مولّد تلقائياً — مكتبة pydeseq2 لـ APL.

مكتبة pydeseq2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydeseq2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDESEQ2_FUNCS = {
    "بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك": "pydeseq2.default_inference.DefaultInference",
    "بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_الفا_مل": "pydeseq2.default_inference.DefaultInference.alpha_mle",
    "بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_ديسبيرسيون_تريند_جاما_جلم": "pydeseq2.default_inference.DefaultInference.dispersion_trend_gamma_glm",
    "بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_فيت_راوغ_ديسبيرسيونس": "pydeseq2.default_inference.DefaultInference.fit_rough_dispersions",
    "بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_فيت_مومينتس_ديسبيرسيونس": "pydeseq2.default_inference.DefaultInference.fit_moments_dispersions",
    "بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_لفك_شرينك_نبينوم_جلم": "pydeseq2.default_inference.DefaultInference.lfc_shrink_nbinom_glm",
    "بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_لين_ريج_مو": "pydeseq2.default_inference.DefaultInference.lin_reg_mu",
    "بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_والد_تيست": "pydeseq2.default_inference.DefaultInference.wald_test",
    "بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_يرلس": "pydeseq2.default_inference.DefaultInference.irls",
    "بيديسيق_2_بريبروسيسينج_ديسيق_2_نورم": "pydeseq2.preprocessing.deseq2_norm",
    "بيديسيق_2_بريبروسيسينج_ديسيق_2_نورم_ترانسفورم": "pydeseq2.preprocessing.deseq2_norm_transform",
    "بيديسيق_2_بريبروسيسينج_ديسيق_2_نورم_فيت": "pydeseq2.preprocessing.deseq2_norm_fit",
    "بيديسيق_2_جريد_سيرتش_جريد_فيت_الفا": "pydeseq2.grid_search.grid_fit_alpha",
    "بيديسيق_2_جريد_سيرتش_جريد_فيت_بيتا": "pydeseq2.grid_search.grid_fit_beta",
    "بيديسيق_2_جريد_سيرتش_جريد_فيت_شرينك_بيتا": "pydeseq2.grid_search.grid_fit_shrink_beta",
    "بيديسيق_2_جريد_سيرتش_فيك_نب_نل": "pydeseq2.grid_search.vec_nb_nll",
    "بيديسيق_2_دس_ديسيق_إحصاءات": "pydeseq2.ds.DeseqStats",
    "بيديسيق_2_دس_ديسيق_إحصاءات_بلوت_MA": "pydeseq2.ds.DeseqStats.plot_MA",
    "بيديسيق_2_دس_ديسيق_إحصاءات_سوماري": "pydeseq2.ds.DeseqStats.summary",
    "بيديسيق_2_دس_ديسيق_إحصاءات_شغّل_والد_تيست": "pydeseq2.ds.DeseqStats.run_wald_test",
    "بيديسيق_2_دس_ديسيق_إحصاءات_لفك_شرينك": "pydeseq2.ds.DeseqStats.lfc_shrink",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط": "pydeseq2.dds.DeseqDataSet",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_إلى_بيكلابل_انداتا": "pydeseq2.dds.DeseqDataSet.to_picklable_anndata",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_بلوت_ديسبيرسيونس": "pydeseq2.dds.DeseqDataSet.plot_dispersions",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_ديسب_فونكتيون": "pydeseq2.dds.DeseqDataSet.disp_function",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_ديسيق_2": "pydeseq2.dds.DeseqDataSet.deseq2",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_ريفيت": "pydeseq2.dds.DeseqDataSet.refit",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_فست": "pydeseq2.dds.DeseqDataSet.vst",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_فست_ترانسفورم": "pydeseq2.dds.DeseqDataSet.vst_transform",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_فست_فيت": "pydeseq2.dds.DeseqDataSet.vst_fit",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_LFC": "pydeseq2.dds.DeseqDataSet.fit_LFC",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_MAP_ديسبيرسيونس": "pydeseq2.dds.DeseqDataSet.fit_MAP_dispersions",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_جينيويس_ديسبيرسيونس": "pydeseq2.dds.DeseqDataSet.fit_genewise_dispersions",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_حجم_فاكتورس": "pydeseq2.dds.DeseqDataSet.fit_size_factors",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_ديسبيرسيون_بريور": "pydeseq2.dds.DeseqDataSet.fit_dispersion_prior",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_ديسبيرسيون_تريند": "pydeseq2.dds.DeseqDataSet.fit_dispersion_trend",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_كالكولات_كوكس": "pydeseq2.dds.DeseqDataSet.calculate_cooks",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_كوكس_اوتلير": "pydeseq2.dds.DeseqDataSet.cooks_outlier",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_كونتراست": "pydeseq2.dds.DeseqDataSet.contrast",
    "بيديسيق_2_دس_ديسيق_بيانات_ضبط_كوند": "pydeseq2.dds.DeseqDataSet.cond",
    "بيديسيق_2_وتيلس_تريميد_سيل_فاريانك": "pydeseq2.utils.trimmed_cell_variance",
    "بيديسيق_2_وتيلس_تريميد_فاريانك": "pydeseq2.utils.trimmed_variance",
    "بيديسيق_2_وتيلس_تريميد_متوسط": "pydeseq2.utils.trimmed_mean",
    "بيديسيق_2_وتيلس_تيست_فاليد_كاونتس": "pydeseq2.utils.test_valid_counts",
    "بيديسيق_2_وتيلس_جلب_نوم_بروسيسيس": "pydeseq2.utils.get_num_processes",
    "بيديسيق_2_وتيلس_حمّل_يكسامبل_بيانات": "pydeseq2.utils.load_example_data",
    "بيديسيق_2_وتيلس_دنب_نل": "pydeseq2.utils.dnb_nll",
    "بيديسيق_2_وتيلس_ديسبيرسيون_تريند": "pydeseq2.utils.dispersion_trend",
    "بيديسيق_2_وتيلس_روبوست_ميثود_من_مومينتس_ديسب": "pydeseq2.utils.robust_method_of_moments_disp",
    "بيديسيق_2_وتيلس_فيت_الفا_مل": "pydeseq2.utils.fit_alpha_mle",
    "بيديسيق_2_وتيلس_فيت_راوغ_ديسبيرسيونس": "pydeseq2.utils.fit_rough_dispersions",
    "بيديسيق_2_وتيلس_فيت_لين_مو": "pydeseq2.utils.fit_lin_mu",
    "بيديسيق_2_وتيلس_فيت_مومينتس_ديسبيرسيونس": "pydeseq2.utils.fit_moments_dispersions",
    "بيديسيق_2_وتيلس_لويس": "pydeseq2.utils.lowess",
    "بيديسيق_2_وتيلس_ماك_MA_بلوت": "pydeseq2.utils.make_MA_plot",
    "بيديسيق_2_وتيلس_ماك_سكاتير": "pydeseq2.utils.make_scatter",
    "بيديسيق_2_وتيلس_متوسط_ابسولوت_ديفياتيون": "pydeseq2.utils.mean_absolute_deviation",
    "بيديسيق_2_وتيلس_ن_ور_مور_ريبليكاتيس": "pydeseq2.utils.n_or_more_replicates",
    "بيديسيق_2_وتيلس_نب_نل": "pydeseq2.utils.nb_nll",
    "بيديسيق_2_وتيلس_نبينوم_GLM": "pydeseq2.utils.nbinomGLM",
    "بيديسيق_2_وتيلس_نبينوم_فن": "pydeseq2.utils.nbinomFn",
    "بيديسيق_2_وتيلس_والد_تيست": "pydeseq2.utils.wald_test",
    "بيديسيق_2_وتيلس_يرلس_سولفير": "pydeseq2.utils.irls_solver",
    "بيديسيق_2_ينفيرينك_ينفيرينك": "pydeseq2.inference.Inference",
    "بيديسيق_2_ينفيرينك_ينفيرينك_الفا_مل": "pydeseq2.inference.Inference.alpha_mle",
    "بيديسيق_2_ينفيرينك_ينفيرينك_ديسبيرسيون_تريند_جاما_جلم": "pydeseq2.inference.Inference.dispersion_trend_gamma_glm",
    "بيديسيق_2_ينفيرينك_ينفيرينك_فيت_راوغ_ديسبيرسيونس": "pydeseq2.inference.Inference.fit_rough_dispersions",
    "بيديسيق_2_ينفيرينك_ينفيرينك_فيت_مومينتس_ديسبيرسيونس": "pydeseq2.inference.Inference.fit_moments_dispersions",
    "بيديسيق_2_ينفيرينك_ينفيرينك_لفك_شرينك_نبينوم_جلم": "pydeseq2.inference.Inference.lfc_shrink_nbinom_glm",
    "بيديسيق_2_ينفيرينك_ينفيرينك_لين_ريج_مو": "pydeseq2.inference.Inference.lin_reg_mu",
    "بيديسيق_2_ينفيرينك_ينفيرينك_والد_تيست": "pydeseq2.inference.Inference.wald_test",
    "بيديسيق_2_ينفيرينك_ينفيرينك_يرلس": "pydeseq2.inference.Inference.irls",
}

PYDESEQ2_CONSTS = {
}

IMPORT_MODULES = ['pydeseq2', 'pydeseq2.dds', 'pydeseq2.default_inference', 'pydeseq2.ds', 'pydeseq2.grid_search', 'pydeseq2.inference', 'pydeseq2.preprocessing', 'pydeseq2.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pydeseq2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDESEQ2_HELP = [
    "# pydeseq2 - مكتبة pydeseq2 للغة APL",
]

_PYDESEQ2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydeseq2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDESEQ2_CONSTS:
        return PYDESEQ2_CONSTS[word]
    if word in PYDESEQ2_FUNCS:
        return PYDESEQ2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDESEQ2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDESEQ2_TOKEN.sub(_pydeseq2_replace, text)

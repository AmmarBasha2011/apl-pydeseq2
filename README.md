Last updated: 2026-12-04

# مكتبة pydeseq2 للغة APL

مكتبة pydeseq2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydeseq2`.

## التثبيت

```
عمار مكتبة تحميل pydeseq2
```

أو من داخل مشروعك:

```apl
استورد pydeseq2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydeseq2`، فلازم تكون متسطبة:

```
pip install pydeseq2
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 72، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك` | `pydeseq2.default_inference.DefaultInference` | دالة |
| `بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_الفا_مل` | `pydeseq2.default_inference.DefaultInference.alpha_mle` | دالة |
| `بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_ديسبيرسيون_تريند_جاما_جلم` | `pydeseq2.default_inference.DefaultInference.dispersion_trend_gamma_glm` | دالة |
| `بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_فيت_راوغ_ديسبيرسيونس` | `pydeseq2.default_inference.DefaultInference.fit_rough_dispersions` | دالة |
| `بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_فيت_مومينتس_ديسبيرسيونس` | `pydeseq2.default_inference.DefaultInference.fit_moments_dispersions` | دالة |
| `بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_لفك_شرينك_نبينوم_جلم` | `pydeseq2.default_inference.DefaultInference.lfc_shrink_nbinom_glm` | دالة |
| `بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_لين_ريج_مو` | `pydeseq2.default_inference.DefaultInference.lin_reg_mu` | دالة |
| `بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_والد_تيست` | `pydeseq2.default_inference.DefaultInference.wald_test` | دالة |
| `بيديسيق_2_افتراضي_ينفيرينك_افتراضي_ينفيرينك_يرلس` | `pydeseq2.default_inference.DefaultInference.irls` | دالة |
| `بيديسيق_2_بريبروسيسينج_ديسيق_2_نورم` | `pydeseq2.preprocessing.deseq2_norm` | دالة |
| `بيديسيق_2_بريبروسيسينج_ديسيق_2_نورم_ترانسفورم` | `pydeseq2.preprocessing.deseq2_norm_transform` | دالة |
| `بيديسيق_2_بريبروسيسينج_ديسيق_2_نورم_فيت` | `pydeseq2.preprocessing.deseq2_norm_fit` | دالة |
| `بيديسيق_2_جريد_سيرتش_جريد_فيت_الفا` | `pydeseq2.grid_search.grid_fit_alpha` | دالة |
| `بيديسيق_2_جريد_سيرتش_جريد_فيت_بيتا` | `pydeseq2.grid_search.grid_fit_beta` | دالة |
| `بيديسيق_2_جريد_سيرتش_جريد_فيت_شرينك_بيتا` | `pydeseq2.grid_search.grid_fit_shrink_beta` | دالة |
| `بيديسيق_2_جريد_سيرتش_فيك_نب_نل` | `pydeseq2.grid_search.vec_nb_nll` | دالة |
| `بيديسيق_2_دس_ديسيق_إحصاءات` | `pydeseq2.ds.DeseqStats` | دالة |
| `بيديسيق_2_دس_ديسيق_إحصاءات_بلوت_MA` | `pydeseq2.ds.DeseqStats.plot_MA` | دالة |
| `بيديسيق_2_دس_ديسيق_إحصاءات_سوماري` | `pydeseq2.ds.DeseqStats.summary` | دالة |
| `بيديسيق_2_دس_ديسيق_إحصاءات_شغّل_والد_تيست` | `pydeseq2.ds.DeseqStats.run_wald_test` | دالة |
| `بيديسيق_2_دس_ديسيق_إحصاءات_لفك_شرينك` | `pydeseq2.ds.DeseqStats.lfc_shrink` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط` | `pydeseq2.dds.DeseqDataSet` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_إلى_بيكلابل_انداتا` | `pydeseq2.dds.DeseqDataSet.to_picklable_anndata` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_بلوت_ديسبيرسيونس` | `pydeseq2.dds.DeseqDataSet.plot_dispersions` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_ديسب_فونكتيون` | `pydeseq2.dds.DeseqDataSet.disp_function` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_ديسيق_2` | `pydeseq2.dds.DeseqDataSet.deseq2` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_ريفيت` | `pydeseq2.dds.DeseqDataSet.refit` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_فست` | `pydeseq2.dds.DeseqDataSet.vst` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_فست_ترانسفورم` | `pydeseq2.dds.DeseqDataSet.vst_transform` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_فست_فيت` | `pydeseq2.dds.DeseqDataSet.vst_fit` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_LFC` | `pydeseq2.dds.DeseqDataSet.fit_LFC` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_MAP_ديسبيرسيونس` | `pydeseq2.dds.DeseqDataSet.fit_MAP_dispersions` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_جينيويس_ديسبيرسيونس` | `pydeseq2.dds.DeseqDataSet.fit_genewise_dispersions` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_حجم_فاكتورس` | `pydeseq2.dds.DeseqDataSet.fit_size_factors` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_ديسبيرسيون_بريور` | `pydeseq2.dds.DeseqDataSet.fit_dispersion_prior` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_فيت_ديسبيرسيون_تريند` | `pydeseq2.dds.DeseqDataSet.fit_dispersion_trend` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_كالكولات_كوكس` | `pydeseq2.dds.DeseqDataSet.calculate_cooks` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_كوكس_اوتلير` | `pydeseq2.dds.DeseqDataSet.cooks_outlier` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_كونتراست` | `pydeseq2.dds.DeseqDataSet.contrast` | دالة |
| `بيديسيق_2_دس_ديسيق_بيانات_ضبط_كوند` | `pydeseq2.dds.DeseqDataSet.cond` | دالة |
| `بيديسيق_2_وتيلس_تريميد_سيل_فاريانك` | `pydeseq2.utils.trimmed_cell_variance` | دالة |
| `بيديسيق_2_وتيلس_تريميد_فاريانك` | `pydeseq2.utils.trimmed_variance` | دالة |
| `بيديسيق_2_وتيلس_تريميد_متوسط` | `pydeseq2.utils.trimmed_mean` | دالة |
| `بيديسيق_2_وتيلس_تيست_فاليد_كاونتس` | `pydeseq2.utils.test_valid_counts` | دالة |
| `بيديسيق_2_وتيلس_جلب_نوم_بروسيسيس` | `pydeseq2.utils.get_num_processes` | دالة |
| `بيديسيق_2_وتيلس_حمّل_يكسامبل_بيانات` | `pydeseq2.utils.load_example_data` | دالة |
| `بيديسيق_2_وتيلس_دنب_نل` | `pydeseq2.utils.dnb_nll` | دالة |
| `بيديسيق_2_وتيلس_ديسبيرسيون_تريند` | `pydeseq2.utils.dispersion_trend` | دالة |
| `بيديسيق_2_وتيلس_روبوست_ميثود_من_مومينتس_ديسب` | `pydeseq2.utils.robust_method_of_moments_disp` | دالة |
| `بيديسيق_2_وتيلس_فيت_الفا_مل` | `pydeseq2.utils.fit_alpha_mle` | دالة |
| `بيديسيق_2_وتيلس_فيت_راوغ_ديسبيرسيونس` | `pydeseq2.utils.fit_rough_dispersions` | دالة |
| `بيديسيق_2_وتيلس_فيت_لين_مو` | `pydeseq2.utils.fit_lin_mu` | دالة |
| `بيديسيق_2_وتيلس_فيت_مومينتس_ديسبيرسيونس` | `pydeseq2.utils.fit_moments_dispersions` | دالة |
| `بيديسيق_2_وتيلس_لويس` | `pydeseq2.utils.lowess` | دالة |
| `بيديسيق_2_وتيلس_ماك_MA_بلوت` | `pydeseq2.utils.make_MA_plot` | دالة |
| `بيديسيق_2_وتيلس_ماك_سكاتير` | `pydeseq2.utils.make_scatter` | دالة |
| `بيديسيق_2_وتيلس_متوسط_ابسولوت_ديفياتيون` | `pydeseq2.utils.mean_absolute_deviation` | دالة |
| `بيديسيق_2_وتيلس_ن_ور_مور_ريبليكاتيس` | `pydeseq2.utils.n_or_more_replicates` | دالة |
| `بيديسيق_2_وتيلس_نب_نل` | `pydeseq2.utils.nb_nll` | دالة |
| `بيديسيق_2_وتيلس_نبينوم_GLM` | `pydeseq2.utils.nbinomGLM` | دالة |
| `بيديسيق_2_وتيلس_نبينوم_فن` | `pydeseq2.utils.nbinomFn` | دالة |
| `بيديسيق_2_وتيلس_والد_تيست` | `pydeseq2.utils.wald_test` | دالة |
| `بيديسيق_2_وتيلس_يرلس_سولفير` | `pydeseq2.utils.irls_solver` | دالة |
| `بيديسيق_2_ينفيرينك_ينفيرينك` | `pydeseq2.inference.Inference` | دالة |
| `بيديسيق_2_ينفيرينك_ينفيرينك_الفا_مل` | `pydeseq2.inference.Inference.alpha_mle` | دالة |
| `بيديسيق_2_ينفيرينك_ينفيرينك_ديسبيرسيون_تريند_جاما_جلم` | `pydeseq2.inference.Inference.dispersion_trend_gamma_glm` | دالة |
| `بيديسيق_2_ينفيرينك_ينفيرينك_فيت_راوغ_ديسبيرسيونس` | `pydeseq2.inference.Inference.fit_rough_dispersions` | دالة |
| `بيديسيق_2_ينفيرينك_ينفيرينك_فيت_مومينتس_ديسبيرسيونس` | `pydeseq2.inference.Inference.fit_moments_dispersions` | دالة |
| `بيديسيق_2_ينفيرينك_ينفيرينك_لفك_شرينك_نبينوم_جلم` | `pydeseq2.inference.Inference.lfc_shrink_nbinom_glm` | دالة |
| `بيديسيق_2_ينفيرينك_ينفيرينك_لين_ريج_مو` | `pydeseq2.inference.Inference.lin_reg_mu` | دالة |
| `بيديسيق_2_ينفيرينك_ينفيرينك_والد_تيست` | `pydeseq2.inference.Inference.wald_test` | دالة |
| `بيديسيق_2_ينفيرينك_ينفيرينك_يرلس` | `pydeseq2.inference.Inference.irls` | دالة |

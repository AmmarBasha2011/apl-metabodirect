# مكتبة metabodirect للغة APL

مكتبة metabodirect للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `metabodirect`.

## التثبيت

```
عمار مكتبة تحميل metabodirect
```

أو من داخل مشروعك:

```apl
استورد metabodirect
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `metabodirect`، فلازم تكون متسطبة:

```
pip install metabodirect
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 36، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميتابوديريكت_إنشاء_نيتوركس_جلب_ارجس` | `metabodirect.create_networks.get_args` | دالة |
| `ميتابوديريكت_إنشاء_نيتوركس_مين` | `metabodirect.create_networks.main` | دالة |
| `ميتابوديريكت_بريبروسيسينج_بيانات_فيلتيرينج` | `metabodirect.preprocessing.data_filtering` | دالة |
| `ميتابوديريكت_بريبروسيسينج_بيانات_نورماليزاتيون` | `metabodirect.preprocessing.data_normalization` | دالة |
| `ميتابوديريكت_بريبروسيسينج_ثيرمو_يدكس_اند_كلاسيس` | `metabodirect.preprocessing.thermo_idx_and_classes` | دالة |
| `ميتابوديريكت_بريبروسيسينج_جلب_سوماري` | `metabodirect.preprocessing.get_summary` | دالة |
| `ميتابوديريكت_بريبروسيسينج_جلب_سوماري_ينديسيس` | `metabodirect.preprocessing.get_summary_indices` | دالة |
| `ميتابوديريكت_بريبروسيسينج_جلب_قائمة_سامبليس` | `metabodirect.preprocessing.get_list_samples` | دالة |
| `ميتابوديريكت_بريبروسيسينج_جلب_ماتريكس` | `metabodirect.preprocessing.get_matrix` | دالة |
| `ميتابوديريكت_بريبروسيسينج_ريوردير_كولومنس` | `metabodirect.preprocessing.reorder_columns` | دالة |
| `ميتابوديريكت_بريبروسيسينج_صفّي_بيك_بريسينك` | `metabodirect.preprocessing.filter_peak_presence` | دالة |
| `ميتابوديريكت_بريبروسيسينج_صفّي_خطأ_بم` | `metabodirect.preprocessing.filter_error_ppm` | دالة |
| `ميتابوديريكت_بريبروسيسينج_صفّي_ك_13` | `metabodirect.preprocessing.filter_c13` | دالة |
| `ميتابوديريكت_بريبروسيسينج_صفّي_مز` | `metabodirect.preprocessing.filter_mz` | دالة |
| `ميتابوديريكت_بريبروسيسينج_عينة_فيلتيرينج` | `metabodirect.preprocessing.sample_filtering` | دالة |
| `ميتابوديريكت_بريبروسيسينج_كالكولات_راتيوس` | `metabodirect.preprocessing.calculate_ratios` | دالة |
| `ميتابوديريكت_بريبروسيسينج_كالكولات_سوماريس` | `metabodirect.preprocessing.calculate_summaries` | دالة |
| `ميتابوديريكت_بريبروسيسينج_كالكولات_كلاسيس` | `metabodirect.preprocessing.calculate_classes` | دالة |
| `ميتابوديريكت_بريبروسيسينج_ماك_ديريكتوريس` | `metabodirect.preprocessing.make_directories` | دالة |
| `ميتابوديريكت_بريبروسيسينج_موليكولار_فورمولا` | `metabodirect.preprocessing.molecular_formula` | دالة |
| `ميتابوديريكت_ترانسفورماتيونس_إنشاء_سيتوسكاب_نيتورك` | `metabodirect.transformations.create_cytoscape_network` | دالة |
| `ميتابوديريكت_ترانسفورماتيونس_جلب_مفاتيح` | `metabodirect.transformations.get_keys` | دالة |
| `ميتابوديريكت_ترانسفورماتيونس_جلب_نود_تابل` | `metabodirect.transformations.get_node_table` | دالة |
| `ميتابوديريكت_ترانسفورماتيونس_سوماريز_ترانسفورماتيونس` | `metabodirect.transformations.summarize_transformations` | دالة |
| `ميتابوديريكت_ترانسفورماتيونس_كالكولات_ترانسفورماتيونس` | `metabodirect.transformations.calculate_transformations` | دالة |
| `ميتابوديريكت_تيست_نورماليزاتيون_اكتب_ر_سكريبت` | `metabodirect.test_normalization.write_r_script` | دالة |
| `ميتابوديريكت_تيست_نورماليزاتيون_جلب_ارجس` | `metabodirect.test_normalization.get_args` | دالة |
| `ميتابوديريكت_تيست_نورماليزاتيون_شغّل_ر` | `metabodirect.test_normalization.run_r` | دالة |
| `ميتابوديريكت_تيست_نورماليزاتيون_عينة_فيلتيرينج` | `metabodirect.test_normalization.sample_filtering` | دالة |
| `ميتابوديريكت_تيست_نورماليزاتيون_مين` | `metabodirect.test_normalization.main` | دالة |
| `ميتابوديريكت_جلب_ارجس_جلب_ارجس` | `metabodirect.get_args.get_args` | دالة |
| `ميتابوديريكت_دياجنوستيكس_بيكس_بير_عينة` | `metabodirect.diagnostics.peaks_per_sample` | دالة |
| `ميتابوديريكت_دياجنوستيكس_خطأ_بير_جمّع` | `metabodirect.diagnostics.error_per_group` | دالة |
| `ميتابوديريكت_دياجنوستيكس_فورمولا_بير_عينة` | `metabodirect.diagnostics.formula_per_sample` | دالة |
| `ميتابوديريكت_ر_كونترول_اكتب_ر_سكريبت` | `metabodirect.r_control.write_r_script` | دالة |
| `ميتابوديريكت_ر_كونترول_شغّل_ر` | `metabodirect.r_control.run_r` | دالة |

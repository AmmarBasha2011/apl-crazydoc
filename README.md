Last updated: 2026-12-08

# مكتبة crazydoc للغة APL

مكتبة crazydoc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `crazydoc`.

## التثبيت

```
عمار مكتبة تحميل crazydoc
```

أو من داخل مشروعك:

```apl
استورد crazydoc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `crazydoc`، فلازم تكون متسطبة:

```
pip install crazydoc
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 32، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كرازيدوك_بلوتس_كرازيدوك_سكيتشير` | `crazydoc.plots.CrazydocSketcher` | دالة |
| `كرازيدوك_بيوتولس_انوتات_ريكورد` | `crazydoc.biotools.annotate_record` | دالة |
| `كرازيدوك_بيوتولس_تسلسل_إلى_انوتاتيد_ريكورد` | `crazydoc.biotools.sequence_to_annotated_record` | دالة |
| `كرازيدوك_بيوتولس_تسلسل_إلى_ريكورد` | `crazydoc.biotools.sequence_to_record` | دالة |
| `كرازيدوك_بيوتولس_ريكوردس_إلى_جينبانك` | `crazydoc.biotools.records_to_genbank` | دالة |
| `كرازيدوك_بيوتولس_نص_هل_تسلسل` | `crazydoc.biotools.string_is_sequence` | دالة |
| `كرازيدوك_كرازيدوك_وريتيرس_اكتب_كرازيدوك` | `crazydoc.crazydoc_writers.write_crazydoc` | دالة |
| `كرازيدوك_كرازيدوك_وريتيرس_اكتب_كرازيسيق` | `crazydoc.crazydoc_writers.write_crazyseq` | دالة |
| `كرازيدوك_كرازيدوك_وريتيرس_ماك_جراوبس` | `crazydoc.crazydoc_writers.make_groups` | دالة |
| `كرازيدوك_وبسيرفيرس_بولد` | `crazydoc.Observers.Bold` | دالة |
| `كرازيدوك_وبسيرفيرس_بولد_يفالوات` | `crazydoc.Observers.Bold.evaluate` | دالة |
| `كرازيدوك_وبسيرفيرس_تشاراكتيرس_وبسيرفير` | `crazydoc.Observers.CharactersObserver` | دالة |
| `كرازيدوك_وبسيرفيرس_تشاراكتيرس_وبسيرفير_اجريجات_فيتوريس_فروم_رونس` | `crazydoc.Observers.CharactersObserver.aggregate_features_from_runs` | دالة |
| `كرازيدوك_وبسيرفيرس_ستيل_وبسيرفير` | `crazydoc.Observers.StyleObserver` | دالة |
| `كرازيدوك_وبسيرفيرس_ستيل_وبسيرفير_اجريجات_فيتوريس_فروم_رونس` | `crazydoc.Observers.StyleObserver.aggregate_features_from_runs` | دالة |
| `كرازيدوك_وبسيرفيرس_ستيل_وبسيرفير_بروسيس_ريكورد_فيتوريس` | `crazydoc.Observers.StyleObserver.process_record_features` | دالة |
| `كرازيدوك_وبسيرفيرس_ستيل_وبسيرفير_بروسيس_فيتور` | `crazydoc.Observers.StyleObserver.process_feature` | دالة |
| `كرازيدوك_وبسيرفيرس_ستيل_وبسيرفير_مسورد_رونس_إلى_ريكورد` | `crazydoc.Observers.StyleObserver.msword_runs_to_record` | دالة |
| `كرازيدوك_وبسيرفيرس_فونت_كولور` | `crazydoc.Observers.FontColor` | دالة |
| `كرازيدوك_وبسيرفيرس_فونت_كولور_يفالوات` | `crazydoc.Observers.FontColor.evaluate` | دالة |
| `كرازيدوك_وبسيرفيرس_كولور_وبسيرفير` | `crazydoc.Observers.ColorObserver` | دالة |
| `كرازيدوك_وبسيرفيرس_كولور_وبسيرفير_بروسيس_فيتور` | `crazydoc.Observers.ColorObserver.process_feature` | دالة |
| `كرازيدوك_وبسيرفيرس_لوير_كاس` | `crazydoc.Observers.LowerCase` | دالة |
| `كرازيدوك_وبسيرفيرس_لوير_كاس_يفالوات` | `crazydoc.Observers.LowerCase.evaluate` | دالة |
| `كرازيدوك_وبسيرفيرس_هيغليغت_كولور` | `crazydoc.Observers.HighlightColor` | دالة |
| `كرازيدوك_وبسيرفيرس_هيغليغت_كولور_يفالوات` | `crazydoc.Observers.HighlightColor.evaluate` | دالة |
| `كرازيدوك_وبسيرفيرس_وبير_كاس` | `crazydoc.Observers.UpperCase` | دالة |
| `كرازيدوك_وبسيرفيرس_وبير_كاس_يفالوات` | `crazydoc.Observers.UpperCase.evaluate` | دالة |
| `كرازيدوك_وبسيرفيرس_ونديرلين` | `crazydoc.Observers.Underline` | دالة |
| `كرازيدوك_وبسيرفيرس_ونديرلين_يفالوات` | `crazydoc.Observers.Underline.evaluate` | دالة |
| `كرازيدوك_وبسيرفيرس_يتاليك` | `crazydoc.Observers.Italic` | دالة |
| `كرازيدوك_وبسيرفيرس_يتاليك_يفالوات` | `crazydoc.Observers.Italic.evaluate` | دالة |

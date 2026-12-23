# مدل‌سازی و تحلیل داده‌های زوال عملکرد برای ارزیابی قابلیت اطمینان (بسته کامل فارسی)

ترجمه منسجم و قطعه‌بندی‌شده، واژه‌نامه یکپارچه بازبینی‌شده، خلاصه ساختاریافته و دو ارائه ۱۶:۹ (تخصصی و بدون پیش‌زمینه) از مقاله مروری زیر:

> **Modeling and Analysis of Performance Degradation Data for Reliability Assessment: A Review**  
> *Song Li, Zhiyong Chen, Qiaobin Liu, Wenku Shi, Kunheng Li*  
> *IEEE Access*, Vol. 8, pp. 74648–74678, 2020 — DOI: `10.1109/ACCESS.2020.2987332`

---

## فایل‌های اصلی

| فایل | توضیح |
|---|---|
| [`presentation_specialist_fa.pdf`](./presentation_specialist_fa.pdf) | **ارائه تخصصی (۱۶:۹ افقی — ۱۴ اسلاید)** شامل نمودارهای SVG فارسی، ۱۴ معادله کلیدی و جداول مروری |
| [`presentation_beginner_fa.pdf`](./presentation_beginner_fa.pdf) | **ارائه عمومی بدون پیش‌زمینه (۱۶:۹ افقی — ۱۳ اسلاید)** با مثال‌های روزمره و بدون فرمول پیچیده |
| [`translation_full_fa.pdf`](./translation_full_fa.pdf) | **متن کامل ترجمه مقاله (PDF — ۲۳ صفحه A4)** با فونت Vazirmatn و فرمول‌های KaTeX |
| [`translation_full_fa.md`](./translation_full_fa.md) | متن کامل ترجمه (Markdown) تا پایان نتیجه‌گیری همراه با ارجاعات درون‌متنی `[1]–[296]` |
| [`summary_fa.md`](./summary_fa.md) | خلاصه جامع، نقشه درختی روش‌ها، ۳ جدول مقایسه‌ای و ۵ محور پژوهشی آینده |
| [`glossary_fa.md`](./glossary_fa.md) | واژه‌نامه دوزبانه یکپارچه و بازبینی‌شده در ۴ بخش موضوعی + شیوه‌نامه ترجمه |
| [`index.html`](./index.html) | صفحه فرود خودکفا برای دانلود مستقیم فایل‌ها و دریافت بسته ZIP |

---

## ساختار پوشه‌ها

- `chunks/` — ۸ قطعه معنایی ترجمه‌شده (`chunk_01.md` تا `chunk_08.md`)
- `build_translation_pdf.py` — اسکریپت تبدیل Markdown به PDF با KaTeX و Chrome Headless
- `presentation_specialist_fa.html` و `presentation_beginner_fa.html` — سورس HTML اسلایدها

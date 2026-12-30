# Retail demand

فایل index.html را مستقیم در مرورگر باز کن.

فایل run.py را از قسمت ساخت ورودی دنبال کن. داخل پوشه پروژه پس از نصب پایتون ۳٫۱۲ و ساخت محیط مجازی، python -m pip install -r requirements.txt و سپس python run.py را اجرا کن. مرز آموزش و آزمون را در کد بررسی کن. اعداد metrics.json مربوط به داده مصنوعی هستند. برای کنترل تکرارپذیری python test_report.py را بزن.

## تمرین جلسه مصاحبه

مرز روز ۱۸۲ را روی داده پیدا کن. میانگین خطای مطلق را با تکرار هفته آخر مقایسه کن. یک تعطیلی اضافه کن و بگو چرا تقسیم تصادفی معتبر نیست.

## ارائه در ۹۰ ثانیه

ابتدا مسئله را با یک مثال بیان کن، مسیر بالا را نشان بده و به یک تصمیم فنی و محدودیتش اشاره کن. بعد کد همان قسمت را باز کن. تغییر شخصی خودت را جدا از کار تولیدشده با کمک هوش مصنوعی معرفی کن.

**سؤال پیشنهادی کارفرما** — Can a weekday and trend model outperform a seven-day benchmark?

**نکته برای پاسخ انگلیسی** — Daily sales are simulated for 210 days. One 28-day forecast is made at day 182. The benchmark repeats the last training week. MAE is measured in units on untouched dates.

**معیار بازبینی** — Run twice with identical input and verify the same CSV and metrics. Try the filter in the saved report.

**نتیجه اجرای نمونه** — Forecast MAE = 5.15 | Baseline MAE = 5.86 | Horizon = 28 days. Synthetic example only.

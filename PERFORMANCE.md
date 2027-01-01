# Performance configuration

Use [the configuration example](examples/performance.py) with Baleropy 0.5.0. The example creates an unconnected bot. Close it with await bot.close() on shutdown.

| Setting | Default | Effect |
|---|---|---|
| AiohttpSession(requests_per_second=8) | None | Space starts by 125 ms across one session. This example is not an official service limit. |
| max_network_retries | 0 | Retry known reads on transport or server errors with full jitter and an 8 second delay ceiling per attempt. |
| retry_on_flood / max_flood_retries | 60 / 5 | Bound automatic waits on 429. Inspect session.rate_limit_delay for remaining cooldown. |
| start_polling(max_concurrent_updates=50) | 50 | Share admission between bots. Track dp.active_polling_tasks for occupied task slots. |
| SimpleRequestHandler(max_background_tasks=100) | 100 | Return 503 while saturated. |
| max_payload_bytes | None | Optional webhook limit in addition to the application limit. |
| bot.download(..., max_bytes=10485760) | None | Stop once decoded chunks exceed the selected budget. |

Metrics is optional. Attach update as outer middleware, handler as inner middleware and request to the session. Counters describe completed middleware calls. Active counts work inside the update middleware. A handled exception may count as success, and request retries form a single logical call. Divide handler_seconds by handlers only when handlers is positive. Metrics(debug=True) emits duration_seconds on debug records. No metrics collector is installed by default.

## راهنمای تنظیم کارایی

نمونهٔ [پیکربندی](examples/performance.py) برای نسخهٔ ۰٫۵٫۰ است. مقدار ۸ درخواست در ثانیه صرفاً نمونه است. محدودیت بین همهٔ ربات‌هایی که از همان نشست استفاده می‌کنند مشترک است. برای شروع، تعداد کارهای هم‌زمان را متناسب با ظرفیت پایگاه داده تنظیم کنید. اگر تعداد کارهای فعال زیاد می‌شود، زمان هندلر و تأخیر نشست را جداگانه بررسی کنید. افزایش هم‌زمانی تضمینی برای کاهش تأخیر نیست.

برای فایل بزرگ مسیر فایل و سقف حجم بدهید. هنگام توقف ربات، نشست را ببندید. نتایج [آزمایش‌های محلی](benchmarks/results/README.md) شامل تأخیر شبکهٔ بله نیستند.

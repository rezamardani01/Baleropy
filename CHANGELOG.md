# Changelog

## Unreleased · 0.5.0 development

- Reduce model private allocation, streamline single-argument callbacks and merge filter overrides safely.
- Preserve ordered middleware execution at depth 1,000 through segmented tasks. Avoid an extra memory storage copy.
- Reserve polling slots before scheduling and expose active_polling_tasks.
- Add optional session pacing, bounded jittered retries for known reads and numeric proxy Retry-After support.
- Restrict file paths and redirects, cap download bytes, close interrupted streams and reject oversized or late webhook requests.
- Remove raw exception messages from framework logs. Add opt-in metrics, duration records and an example.
- Add offline benchmarks, archived evidence, a same-runner regression check, Windows and Python 3.15 CI coverage and bilingual guides.
- Review migration effects in SECURITY.md and ARCHITECTURE.md, especially custom redirecting servers and ContextVars in unusually deep middleware.

## 0.4.0

- Add 22 Bot API operations covering private topics, command lists, profile settings and photos, refunds, wallet records, balances, settlements and daily cashout.
- Add a separate Safir v3 client and signed Mini App data validation. Add deep links, disabled buttons, expandable text and UTF-16 entity extraction.
- Reuse typed response adapters and reduce dispatch overhead. Bound polling tasks, drain sibling pollers on failure and return HTTP 503 when background webhook capacity is exhausted.
- Stream downloads, guard Redis data merges, reclaim cleared FSM records and reduce accidental logging of request credentials.

### Migration from 0.3.6

- Handle BaleRetryAfter on sends, refunds and other writes. The session only replays reads and deleteWebhook on eligible 429 responses.
- Keep callback data within 1–64 UTF-8 bytes and polling limits within 1–100. Topic replies now inherit the current thread. Existing sticker list spelling still works.
- Redis merges require WATCH/MULTI/EXEC support. Set max_background_tasks on SimpleRequestHandler to tune webhook capacity. Provide retry handling upstream.
- Install from PyPI with `python -m pip install baleropy==0.4.0`. See README.md for installation, API_COVERAGE.md for wire names and BENCHMARK_RESULTS.md for local measurements.


## 0.3.6

- `Dispatcher.run_polling` / `start_polling` accept a plain token string.
- Add `@dp.on_connect` and `@dp.on_disconnect` callbacks fired when polling loses/regains Bale.
- Polling now waits and retries when the network is down at startup, and keeps running after an unexpected API or decode error from `getUpdates`.

## 0.3.5

- Fix `skip_updates=True` hanging forever: Bale keeps returning fresh updates, so skipping now stops at the first partial page and is capped at 100 rounds.

## 0.3.4

- Stop polling cleanly on Ctrl+C and wait for pending polling tasks to finish cancellation.
- Use `Dispatcher.run_polling()` in examples for simpler shutdown handling.

## 0.3.3

- Publish from GitHub Actions with PyPI Trusted Publishing to restore verifiable provenance.

## 0.3.2

- Use explicit `Button.inline` rows for the colored-keyboard example instead of `adjust()`.

## 0.3.1

- Accept nested `buttons=` rows when editing message text, captions, and inline keyboards.
- Update keyboard examples to use explicit `Button.inline` and `Button.text` rows without `adjust()`.

## 0.3.0

- Serialize FSM processing for updates sharing a storage key within the same process.
- Add `@dp.unknown()` handlers for update types not modeled by the library.
- Stream `FSInputFile` uploads in chunks instead of loading the whole file into memory.
- Add Telethon-style `Button` factories and nested rows via `buttons=` on message shortcuts.

## 0.2.0

- Published on PyPI as **`balegram-api`** (`pip install balegram-api`); the import name stays `balegram`.
- Colored buttons: `style` on inline/reply buttons (`ButtonStyle`), `style=` in the keyboard builders.
- Chat ids are always sent as strings (Bale rejects an integer `chat_id` on `sendChatAction`).
- 429 handling: retry by default, one pause shared by all requests of a bot, bounded attempts.
- `Dispatcher.start_polling(max_concurrent_updates=...)`; API errors are logged as one line.
- Documented length limits are validated client-side.
- New helpers: deep links, Markdown helpers, `split_text`, `ChatActionSender`, `MediaGroupBuilder`,
  `InlineKeyboardBuilder.from_markup/copy`, `Bot.business()`.
- New filters: `MagicData`, `ExceptionTypeFilter`, `ExceptionMessageFilter`; `F.a == F.b`; `get_flag`.
- A handler parameter named `event` always receives the event.
- `Message.reply_markup` no longer drops an update when Bale sends an unexpected shape.

## 0.1.0

First release: Bot API client, routers, middlewares, filters, FSM, polling and webhook.

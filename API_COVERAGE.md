# Bale API coverage · 0.4.0

Source: [Bot API](https://docs.bale.ai/). Comparison with bee5ef0 counts public symbols and documented wire names, including inherited fields and aliases. Coverage does not establish server acceptance or validate undocumented defaults. A dash means no table entries. ! denotes a field marked required in a method table. The Python column lists additional accepted names. Consult the method class for limits and defaults.

## Bot API methods

- 0.3.6 · 50/72 symbols (69.4%), 140/182 listed fields.
- 0.4.0 · 72/72 symbols (100.0%), 182/182 listed fields.

|Name|0.3.6 gaps|0.4.0|Official fields|Python extras|
|---|---|---|---|---|
|getUpdates|—|present|offset, limit, timeout|—|
|setWebhook|—|present|url!|—|
|deleteWebhook|—|present|—|—|
|getWebhookInfo|—|present|—|—|
|getMe|—|present|—|—|
|sendMessage|message_thread_id|present|chat_id!, text!, reply_to_message_id, message_thread_id, reply_markup|—|
|forwardMessage|—|present|chat_id!, from_chat_id!, message_id!|—|
|copyMessage|—|present|chat_id!, from_chat_id!, message_id!|—|
|sendPhoto|from_chat_id, message_thread_id|present|chat_id!, from_chat_id!, photo!, caption, reply_to_message_id, reply_markup, message_thread_id|—|
|sendAudio|message_thread_id|present|chat_id!, audio!, caption, reply_to_message_id, reply_markup, message_thread_id|—|
|sendDocument|message_thread_id|present|chat_id!, document!, caption, reply_to_message_id, reply_markup, message_thread_id|—|
|sendVideo|message_thread_id|present|chat_id!, video!, caption, reply_to_message_id, reply_markup, message_thread_id|—|
|sendAnimation|message_thread_id|present|chat_id!, animation!, reply_to_message_id, reply_markup, message_thread_id|caption|
|sendVoice|message_thread_id|present|chat_id!, voice!, caption, reply_to_message_id, reply_markup, message_thread_id|—|
|sendMediaGroup|—|present|chat_id!, media!, reply_to_message_id|—|
|sendLocation|—|present|chat_id!, latitude!, longitude, horizontal_accuracy, reply_to_message_id, reply_markup|—|
|sendContact|—|present|chat_id!, phone_number!, first_name!, last_name, reply_to_message_id, reply_markup|—|
|sendChatAction|—|present|chat_id!, action!|—|
|getFile|—|present|file_id!|—|
|answerCallbackQuery|—|present|callback_query_id!, text, show_alert|—|
|askReview|—|present|user_id!, delay_seconds!|—|
|banChatMember|—|present|chat_id!, user_id!|—|
|unbanChatMember|—|present|chat_id!, user_id!, only_if_banned|—|
|promoteChatMember|—|present|chat_id!, user_id!, can_change_info, can_post_messages, can_edit_messages, can_delete_messages, can_manage_video_chats, can_invite_users, can_restrict_members|—|
|leaveChat|—|present|chat_id!|—|
|getChat|—|present|chat_id!|—|
|getChatAdministrators|—|present|chat_id!|—|
|getChatMembersCount|—|present|chat_id!|—|
|getChatMember|—|present|chat_id!, user_id!|—|
|pinChatMessage|—|present|chat_id!, message_id!|—|
|unpinChatMessage|—|present|chat_id!, message_id|—|
|unpinAllChatMessages|—|present|chat_id!|—|
|setChatTitle|—|present|chat_id!, title!|—|
|setChatDescription|—|present|chat_id!, description!|—|
|deleteChatPhoto|—|present|chat_id!|—|
|createChatInviteLink|—|present|chat_id!|—|
|revokeChatInviteLink|—|present|chat_id!, invite_link!|—|
|exportChatInviteLink|—|present|chat_id!|—|
|createForumTopic|absent|present|chat_id!, name!|—|
|editForumTopic|absent|present|chat_id!, message_thread_id!, name|—|
|deleteForumTopic|absent|present|chat_id!, message_thread_id!|—|
|setMyCommands|absent|present|commands!|—|
|getMyCommands|absent|present|—|—|
|deleteMyCommands|absent|present|—|—|
|setMySettings|absent|present|can_join_groups, has_topics_enabled, allows_users_to_create_topics|—|
|setMyName|absent|present|name!|—|
|getMyName|absent|present|—|—|
|setMyDescription|absent|present|description|—|
|getMyDescription|absent|present|—|—|
|setMyShortDescription|absent|present|short_description|—|
|getMyShortDescription|absent|present|—|—|
|setMyProfilePhoto|absent|present|photo!|—|
|removeMyProfilePhoto|absent|present|—|—|
|editMessageText|—|present|chat_id!, message_id!, text!, reply_markup|—|
|editMessageCaption|—|present|chat_id!, message_id!, caption, reply_markup|—|
|editMessageReplyMarkup|—|present|chat_id!, message_id!, reply_markup|—|
|deleteMessage|—|present|chat_id!, message_id!|—|
|sendSticker|—|present|chat_id!, sticker!|caption, reply_markup, reply_to_message_id|
|uploadStickerFile|—|present|user_id!, sticker!|—|
|createNewStickerSet|sticker|present|user_id!, name!, title!, sticker!|stickers|
|addStickerToSet|—|present|user_id!, name!, sticker!|—|
|sendInvoice|message_thread_id|present|chat_id!, title!, description!, payload!, provider_token!, prices!, photo_url, reply_to_message_id, message_thread_id|—|
|createInvoiceLink|—|present|title!, description!, payload!, provider_token!, prices!|—|
|answerPreCheckoutQuery|—|present|pre_checkout_query_id!, ok!, error_message|—|
|inquireTransaction|—|present|transaction_id|—|
|refundTransaction|absent|present|user_id!, transaction_id!, amount|—|
|refundStarPayment|absent|present|user_id!, telegram_payment_charge_id!|—|
|getWalletTransactions|absent|present|provider_token!, page_number, page_size, from_date, to_date|—|
|getWalletBalance|absent|present|provider_token!|—|
|settlement|absent|present|provider_token!, request_id!|—|
|inquireSettlement|absent|present|provider_token!, request_id!|—|
|setDailyCashout|absent|present|provider_token!, enabled!|—|
## Named types

- 0.3.6 · 43/55 symbols (78.2%), 194/238 listed fields.
- 0.4.0 · 55/55 symbols (100.0%), 238/238 listed fields.

|Name|0.3.6 gaps|0.4.0|Official fields|Python extras|
|---|---|---|---|---|
|Update|—|present|update_id, message, edited_message, callback_query, pre_checkout_query|—|
|WebhookInfo|—|present|url|—|
|User|allows_users_to_create_topics, can_join_groups, has_main_web_app, has_topics_enabled|present|id, is_bot, first_name, last_name, username, language_code, has_main_web_app, has_topics_enabled, allows_users_to_create_topics, can_join_groups|—|
|Chat|—|present|id, type, title, username, first_name, last_name|—|
|ChatFullInfo|—|present|id, type, title, username, first_name, last_name, photo, bio, description, invite_link, linked_chat_id|—|
|Message|forum_topic_created, message_thread_id|present|message_id, message_thread_id, from, date, chat, sender_chat, forward_from, forward_from_chat, forward_from_message_id, forward_date, reply_to_message, edit_date, media_group_id, text, entities, animation, audio, document, photo, sticker, video, voice, caption, caption_entities, contact, location, new_chat_members, left_chat_member, invoice, successful_payment, web_app_data, reply_markup, forum_topic_created|—|
|MessageId|—|present|message_id|—|
|ForumTopic|absent|present|message_thread_id, name|—|
|ForumTopicCreated|absent|present|—|name|
|MessageEntity|—|present|type, offset, length|—|
|PhotoSize|—|present|file_id, file_unique_id, width, height, file_size|—|
|Animation|—|present|file_id, file_unique_id, width, height, duration, thumbnail, file_name, mime_type, file_size|—|
|Audio|—|present|file_id, file_unique_id, duration, title, file_name, mime_type, file_size|—|
|Document|—|present|file_id, file_unique_id, thumbnail, file_name, mime_type, file_size|—|
|Video|—|present|file_id, file_unique_id, width, height, duration, file_name, mime_type, file_size|—|
|Voice|—|present|file_id, file_unique_id|duration, file_size, mime_type|
|Contact|—|present|phone_number, first_name, last_name, user_id|—|
|Location|—|present|longitude, latitude|—|
|Invoice|—|present|title, description, total_amount|—|
|File|—|present|file_id, file_unique_id, file_size, file_path|—|
|ReplyKeyboardMarkup|—|present|keyboard|—|
|KeyboardButton|—|present|text, request_contact, request_location, web_app, style|—|
|InlineKeyboardMarkup|—|present|inline_keyboard|—|
|InlineKeyboardButton|disabled|present|text, url, callback_data, web_app, copy_text, style, disabled|—|
|ReplyKeyboardRemove|—|present|remove_keyboard|—|
|CallbackQuery|—|present|id, from, message, data|—|
|WebAppData|—|present|data|—|
|WebAppInfo|—|present|url|—|
|CopyTextButton|—|present|text|—|
|BotCommand|absent|present|command, description|—|
|BotName|absent|present|name|—|
|BotDescription|absent|present|description|—|
|BotShortDescription|absent|present|short_description|—|
|ChatMember|—|present|—|can_change_info, can_delete_messages, can_edit_messages, can_invite_users, can_manage_video_chats, can_pin_messages, can_post_messages, can_post_stories, can_promote_members, can_restrict_members, can_send_audios, can_send_documents, can_send_messages, can_send_photos, can_send_videos, is_member, status, user|
|ChatMemberOwner|absent|present|status, user|can_change_info, can_delete_messages, can_edit_messages, can_invite_users, can_manage_video_chats, can_pin_messages, can_post_messages, can_post_stories, can_promote_members, can_restrict_members, can_send_audios, can_send_documents, can_send_messages, can_send_photos, can_send_videos, is_member|
|ChatMemberAdministrator|absent|present|status, user, can_delete_messages, can_manage_video_chats, can_restrict_members, can_promote_members, can_change_info, can_invite_users, can_post_stories, can_post_messages, can_edit_messages, can_pin_messages|can_send_audios, can_send_documents, can_send_messages, can_send_photos, can_send_videos, is_member|
|ChatMemberMember|absent|present|status, user|can_change_info, can_delete_messages, can_edit_messages, can_invite_users, can_manage_video_chats, can_pin_messages, can_post_messages, can_post_stories, can_promote_members, can_restrict_members, can_send_audios, can_send_documents, can_send_messages, can_send_photos, can_send_videos, is_member|
|ChatMemberRestricted|absent|present|status, user, is_member, can_send_messages, can_send_audios, can_send_documents, can_send_photos, can_send_videos, can_change_info, can_invite_users, can_pin_messages|can_delete_messages, can_edit_messages, can_manage_video_chats, can_post_messages, can_post_stories, can_promote_members, can_restrict_members|
|ChatPhoto|—|present|small_file_id, small_file_unique_id, big_file_id, big_file_unique_id|—|
|ResponseParameters|—|present|retry_after|—|
|InputMedia|—|present|—|caption, media, thumbnail|
|InputMediaPhoto|—|present|type, media, caption|thumbnail|
|InputMediaVideo|—|present|type, media, thumbnail, caption, width, height, duration|—|
|InputMediaAnimation|—|present|type, media, thumbnail, caption, width, height, duration|—|
|InputMediaAudio|—|present|type, media, thumbnail, caption, duration, title|—|
|InputMediaDocument|—|present|type, media, thumbnail, caption|—|
|InputFile|—|present|—|—|
|InputProfilePhoto|absent|present|—|photo, type|
|InputProfilePhotoStatic|absent|present|type, photo|—|
|Sticker|—|present|file_id, file_unique_id, type, width, height, file_size|—|
|StickerSet|—|present|name, title, stickers, thumbnail|—|
|LabeledPrice|—|present|label, amount|—|
|PreCheckoutQuery|—|present|id, from, currency, total_amount, invoice_payload|—|
|SuccessfulPayment|—|present|currency, total_amount, invoice_payload, telegram_payment_charge_id, provider_payment_charge_id|—|
|Transaction|provider_payment_charge_id|present|id, status, userID, amount, createdAt, provider_payment_charge_id|—|

## Compatibility and interpretation

- sendPhoto lists from_chat_id as mandatory, although its description refers to a forwarded message. Kept optional for existing callers. createNewStickerSet lists sticker as an array. Pass sticker= for that spelling. Legacy stickers= retains its original wire spelling. Never pass both.
- getStickerSet and setChatPhoto are retained compatibility extensions without dedicated method headings. The animation caption is also retained. Topic icons are ignored by Bale and are not exposed. ForumTopicCreated has no required field table. Extra properties are retained.
- ChatMember already handled all four roles through status in 0.3.6. New named variants are available for explicit validation. Generic responses still use ChatMember. InputProfilePhoto is currently InputProfilePhotoStatic.
- Wallet record creditDebit defaults to zero when absent. Provider token is excluded from repr, not from request serialization. Use a saved request UUID to inquire after an uncertain settlement.
- [Safir v3](https://docs.bale.ai/safir) has independent credentials and two operations, send_message and upload_file. The separate module models MessageData, Message, ReplyMarkup, Button, OTPMessage, ErrorInfo and their responses. It accepts both phone prefixes described in the phone section.
- [Mini Apps](https://docs.bale.ai/miniapp) use server-side init data validation. Client JavaScript events are outside the Python Bot API. [Formatting](https://docs.bale.ai/markdown-formatting) and [links](https://docs.bale.ai/links) are not included in the method counts.

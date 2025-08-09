
from telethon import TelegramClient
import asyncio

print("🔐 Вхідні дані для запуску Telegram-бота:")
try:
    api_id = int(input("Введіть свій api_id: "))
    api_hash = input("Введіть свій api_hash: ")
    chat_input = input("Введіть список чатів через кому (наприклад: t.me/group1,t.me/channel2): ")
    target_chats = [chat.strip() for chat in chat_input.split(',')]
    comment_text = input("Введіть текст коментаря, який має залишати бот: ")
    delay_seconds = int(input("Через скільки секунд повторювати перевірку? (наприклад: 300): "))

    client = TelegramClient('user_session', api_id, api_hash)

    async def comment_on_last_message():
        for chat in target_chats:
            try:
                messages = await client.get_messages(chat, limit=1)
                if messages:
                    message = messages[0]
                    if message.__class__.__name__ != "Message":
                        print(f"⏭ Службове повідомлення в {chat}, пропущено.")
                        continue

                    replies = await message.get_replies()
                    me = await client.get_me()
                    already_commented = any(reply.sender_id == me.id for reply in replies)
                    if not already_commented:
                        await message.reply(comment_text)
                        print(f"✅ Прокоментовано: {chat}")
                    else:
                        print(f"⏭ Уже коментував у: {chat}")
            except Exception as e:
                print(f"⚠️ Помилка у {chat}: {e}")

    async def loop_forever():
        while True:
            await comment_on_last_message()
            print(f"⏳ Очікування {delay_seconds} секунд перед наступною перевіркою...")
            await asyncio.sleep(delay_seconds)

    with client:
        client.loop.run_until_complete(loop_forever())

except Exception as e:
    print(f"❌ Сталася помилка: {e}")
    input("Натисніть Enter для виходу...")

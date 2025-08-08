import asyncio
from datetime import datetime
from telethon import TelegramClient
from telethon.sessions import StringSession

# Параметры
ENABLE = True
CHAT_ID = '-1002663007006'   # твой chat_id (строка)
MESSAGE = 'ферма'                # сообщение — строка!
API_ID = 28580560            # число
API_HASH = 'bdf3e4210dca16bccfc5e22ace47fe7d'  # строка, в кавычках
PHONE_NUMBER = '+380965436298'  # строка с кодом страны
INTERVAL_SECONDS = 14402

STRING_SESSION = ''  # если есть — вставь сюда, иначе оставь пустым

last_send = None
client = None

async def main():
    global client, last_send

    if not ENABLE:
        print(f"[{datetime.now()}] Отправка отключена (ENABLE=False)")
        return

    try:
        if STRING_SESSION:
            client = TelegramClient(StringSession(STRING_SESSION), API_ID, API_HASH)
        else:
            client = TelegramClient('anon', API_ID, API_HASH)

        await client.start(phone=PHONE_NUMBER)
        print(f"[{datetime.now()}] Клиент Telegram запущен")
    except Exception as e:
        print(f"Ошибка запуска клиента: {e}")
        return

    while True:
        try:
            now = datetime.now()
            if last_send is None or (now - last_send).total_seconds() >= INTERVAL_SECONDS:
                try:
                    chat_id = int(CHAT_ID) if CHAT_ID.startswith('-') or CHAT_ID.isdigit() else CHAT_ID
                except Exception:
                    chat_id = CHAT_ID

                await client.send_message(chat_id, MESSAGE)
                print(f"[{now}] Сообщение отправлено.")
                last_send = now
            else:
                wait_time = INTERVAL_SECONDS - (now - last_send).total_seconds()
                print(f"[{now}] Ждём {wait_time:.0f} секунд до следующей отправки.")

        except Exception as e:
            print(f"[{datetime.now()}] Ошибка в основном цикле: {e}")

        await asyncio.sleep(5)

if __name__ == '__main__':
    asyncio.run(main())

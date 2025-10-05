import asyncio
from kuri import Kuri, utils

async def main():
    # Конфигурация
    api_id = 27176871
    api_hash = '853c1685bfd752d21b939db40e0cd477'
    
    # Создание клиента
    client = Kuri(
        "my_session",
        api_id=api_id,
        api_hash=api_hash
    )
    
    # Установка DC
    client.session.set_dc(2, "149.154.167.40", 443)
    
    try:
        await client.start()
        print("✅ Успешно авторизован!")
        
        # Здесь должен быть ваш код с cakes_amount, username и message
        # Например:
        cakes_amount = 5  # количество NFT для выдачи
        username = "username_here"  # замените на нужный username
        
        for _ in range(cakes_amount):
            async for gift in client.get_chat_gifts("me", exclude_unlimited=True, limit=1):
                result = await gift.transfer(f"@{username}")
                print(result)
                break
            else:
                print("❌ Нет доступных NFT для выдачи.")
                # Если нужно отправить сообщение, раскомментируйте:
                # await message.reply("❌ Нет доступных NFT для выдачи.")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
    finally:
        await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())
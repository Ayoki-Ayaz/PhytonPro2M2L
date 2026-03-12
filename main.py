import discord

WASTE_DATA = {
    "plastik şişe": (
        "🪴 **Saksı**\n"
        "Şişenin alt yarısını kes, dibine küçük delikler aç, toprak doldurup bitki ek.\n\n"
        "✏️ **Kalemlik**\n"
        "Şişenin üst kısmını kes, kenarları bantla kapla, boya veya kağıtla süsle."
    ),
    "gazete": (
        "🗑️ **Çöp Kovası**\n"
        "Birkaç gazeteyi üst üste koy, köşelerden içe doğru katla, dibe bastır, sepet şekli ver.\n\n"
        "🎁 **Ambalaj Kağıdı**\n"
        "Gazeteyi düz yay, hediyeni ortaya koy, köşelerini içe kıvırarak bantla."
    ),
    "karton kutu": (
        "📚 **Kitaplık**\n"
        "Kutuyu yan yatır, içini boya veya kağıtla kapla, raflar arasına yerleştir.\n\n"
        "🗂️ **Dosyalık**\n"
        "Kutunun üstünü 45 derece eğik kes, masanın üstüne koy, kağıtlarını içine diz."
    ),
    "teneke kutu": (
        "✏️ **Kalemlik**\n"
        "Kenarları zımparayla düzelt, dış yüzeyi boya veya ip sararak süsle.\n\n"
        "🕯️ **Mumluk**\n"
        "Çiviyle yan yüzeye desen delin, içine kum doldur, üstüne mum yerleştir."
    ),
    "cam şişe": (
        "💐 **Vazo**\n"
        "Şişeyi iyice yıka, içine su doldur, çiçeklerini yerleştir, renkli ip sararak süsle.\n\n"
        "🕯️ **Şamdan**\n"
        "İçine biraz kum doldur, boynuna mum oturt, etrafını taş veya boncukla süsle."
    ),
    "kot pantolon": (
        "👜 **Çanta**\n"
        "Paçaları diz hizasından kes, alt açığını dik, bel kısmına kumaş şerit dikip sap yap.\n\n"
        "✂️ **Şort**\n"
        "İstediğin boyu belirle, düz bir çizgi boyunca kes, kenarları makasla saçaklandır."
    ),
    "eski tişört": (
        "🧺 **Bez Torba**\n"
        "Tişörtü ters çevir, kolları ve yakayı kes, alt kenarını dik, torbaya dönüştür.\n\n"
        "🧹 **Temizlik Bezi**\n"
        "Tişörtü yıka, 20x20 cm kareler halinde kes, kenarları çözülmesin diye hafifçe yak."
    ),
}

NOT_FOUND_MSG = "❌ Bulunamadı. Dene: plastik şişe, gazete, karton kutu, teneke kutu, cam şişe, kot pantolon, eski tişört"

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"✅ Bot hazır: {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith("!atik "):
        query = message.content[6:].lower().strip()
        result = next((v for k, v in WASTE_DATA.items() if k in query), None)

        if result:
            await message.channel.send(f"♻️ **{query}** ile yapabileceklerin:\n\n{result}")
        else:
            await message.channel.send(NOT_FOUND_MSG)

TOKEN = "Token"
client.run(TOKEN)
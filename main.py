# discord-bot
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="/", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot aktif: {bot.user.name}")
    try:
        synced = await bot.tree.sync()
        print(f"{len(synced)} komut senkronize edildi.")
    except Exception as e:
        print(e)

# Drop Butonu Sınıfı
class DropView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Alındı ✓", style=discord.ButtonStyle.secondary, emoji="🎁", custom_id="drop_al")
    async def drop_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Butonu devre dışı bırakıyoruz ki başkası tıklayamasın
        button.disabled = True
        
        # 1. Kullanıcıya DM üzerinden gönderilecek gizli mesaj (Buraya hesap bilgilerini yazabilirsin)
        dm_mesaji = "Tebrikler! Kazandığın nitro promo / hesap bilgisi: **BURAYA_HESAP_BILGISINI_YAZ**"
        
        try:
            await interaction.user.send(dm_mesaji)
        except discord.Forbidden:
            # Eğer kullanıcının DM'leri kapalıysa
            await interaction.response.send_message(f"Gözün aydın {interaction.user.mention}, hesabı kaptın ancak DM kutun kapalı olduğu için bilgileri gönderemedim! Lütfen DM'lerini aç.", ephemeral=True)
            return

        # 2. Kanaldaki mesajı güncelliyoruz (Görseldeki yapı)
        kazanan_metni = f"Gözün aydın {interaction.user.mention}, hesabı cebe indirdin. Diğer arkadaşlar bir daki sefere artık. 🤠"
        
        embed = discord.Embed(
            title="nitro promo Drop",
            description=kazanan_metni,
            color=discord.Color.from_str("#2b2d31")
        )

        await interaction.response.edit_message(embed=embed, view=self)

# /drop Komutu
@bot.tree.command(name="drop", description="Yeni bir drop başlatır ve DM'den ödül gönderir.")
async def drop(interaction: discord.Interaction):
    embed = discord.Embed(
        title="nitro promo Drop",
        description="🎁 **nitro promo Drop** başladı!\n\nÖdülü kapmak için aşağıdaki **Alındı** butonuna ilk basan sen ol! 🤠",
        color=discord.Color.from_str("#2b2d31")
    )
    
    view = DropView()
    await interaction.response.send_message(embed=embed, view=view)

# Bot Tokenini buraya yaz
bot.run("MTUzNzM4NTk2MDkyMzMzMjY0OQ.GFHCzL.vmRBBmeajpOZJB5SFGts9x4R8RIVtWKpVHty3E")

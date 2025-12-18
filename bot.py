import discord
from discord.ext import tasks, commands
import os
from dotenv import load_dotenv

# Load secrets
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

# --- CONFIGURATION ---
CHANNEL_ID = 1450381553803722782 
TIMER_MINUTES = 5 
# ---------------------

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# Links used in buttons and descriptions
CLAIM_URL = "https://discord.gg/dfKXK4Ak6Q"
VERIFY_URL = "https://restorecord.com/verify/Social%20Lounge%20%C2%B7%20Egirls%20%C2%B7%20Nitro%20%C2%B7%20Giveaways"

class RewardButtons(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(discord.ui.Button(label="Claim Rewards", url=CLAIM_URL, style=discord.ButtonStyle.link, emoji="🪄"))
        self.add_item(discord.ui.Button(label="Verification", url=VERIFY_URL, style=discord.ButtonStyle.link, emoji="✅"))

def get_nitro_embed():
    embed = discord.Embed(
        title="Nitro Payout Success!",
        description=(
            f"A member has successfully claimed **1 month of Discord Nitro** 💎\n"
            f"Complete your tasks and [claim your reward]({CLAIM_URL})! 🪄\n\n"
            f"Click on \"[Verification]({VERIFY_URL})\" **To Verify Yourself** to "
            "unlock your Nitro gift link instantly!"
        ),
        color=0xff73fa # Nitro Pink
    )
    
    # Direct image link for the thumbnail (Nitro Icon)
    embed.set_thumbnail(url="https://media.discordapp.net/attachments/1166088496218390598/1358820484476829836/image.png?ex=6944c171&is=69436ff1&hm=c34cab0e3f2b2209a39c902758fc25206d5a12cc5d3e4a220cfa5d08ab600de7&=&format=webp&quality=lossless")
    
    # The green status bar image at the bottom
    embed.set_image(url="https://media.discordapp.net/attachments/1166088496218390598/1358820484476829836/image.png?ex=6944c171&is=69436ff1&hm=c34cab0e3f2b2209a39c902758fc25206d5a12cc5d3e4a220cfa5d08ab600de7&=&format=webp&quality=lossless")
    
    embed.set_footer(text="Nitro Rewards System")
    return embed

@tasks.loop(minutes=TIMER_MINUTES)
async def automated_message():
    channel = bot.get_channel(CHANNEL_ID)
    if channel is None:
        print("Error: Could not find channel. Ensure the ID is correct.")
        return

    embed = get_nitro_embed()
    await channel.send(embed=embed, view=RewardButtons())
    print(f"Nitro message sent at {discord.utils.utcnow()}")

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')
    # Check if the loop is already running before starting
    if not automated_message.is_running():
        automated_message.start()

bot.run(TOKEN)
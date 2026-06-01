import discord
import os
import json
from discord.ext import commands

from Tools.utils import getGuildPrefix
from Tools.translate import Translate

# ------------------------ INTENTS ------------------------ #

intents = discord.Intents.default()
intents.members = True

# Pour discord.py 2.x
try:
    intents.message_content = True
except AttributeError:
    pass

# ------------------------ BOT ------------------------ #

bot = commands.Bot(
    command_prefix=getGuildPrefix,
    intents=intents
)

# Supprime la commande help par défaut
bot.remove_command("help")

# Traduction
bot.translate = Translate()

# ------------------------ LOAD COGS ------------------------ #

if __name__ == "__main__":
    for filename in os.listdir("Cogs"):
        if filename.endswith(".py"):
            try:
                bot.load_extension(f"Cogs.{filename[:-3]}")
                print(f"[+] Cog chargé : {filename}")
            except Exception as e:
                print(f"[-] Erreur dans {filename}")
                print(e)

# ------------------------ EVENTS ------------------------ #

@bot.event
async def on_ready():
    print("--------------------------------")
    print(f"Connecté en tant que {bot.user}")
    print(f"Discord.py : {discord.__version__}")
    print("--------------------------------")

    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="?help"
        )
    )

# ------------------------ RUN ------------------------ #

try:
    with open("config.json", "r", encoding="utf-8") as config:
        data = json.load(config)

    token = data["token"]

    bot.run(token)

except FileNotFoundError:
    print("config.json introuvable.")
except KeyError:
    print("La clé 'token' est absente du config.json.")
except Exception as e:
    print(f"Erreur au démarrage : {e}")
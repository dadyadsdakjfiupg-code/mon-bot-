import re
from discord.ext import commands

# Détection des invitations Discord
INVITE_REGEX = re.compile(
    r"(https?://)?(www\.)?(discord\.gg|discord\.com/invite)/[A-Za-z0-9]+",
    re.IGNORECASE
)

# Détection des liens
LINK_REGEX = re.compile(
    r"https?://\S+|www\.\S+",
    re.IGNORECASE
)


class AntiLink(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):

        if message.author.bot:
            return

        if not message.guild:
            return

        # Ignore les administrateurs
        if message.author.guild_permissions.administrator:
            return

        # Anti-invite Discord
        if INVITE_REGEX.search(message.content):
            try:
                await message.delete()
            except:
                pass

            await message.channel.send(
                f"{message.author.mention}, les invitations Discord sont interdites.",
                delete_after=5
            )
            return

        # Anti-lien
        if LINK_REGEX.search(message.content):
            try:
                await message.delete()
            except:
                pass

            await message.channel.send(
                f"{message.author.mention}, les liens sont interdits.",
                delete_after=5
            )


def setup(bot):
    bot.add_cog(AntiLink(bot))
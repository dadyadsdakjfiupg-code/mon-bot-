import discord
from discord.ext import commands
from Tools.utils import getConfig, updateConfig
from datetime import datetime

class AntiBotCog(commands.Cog, name="Anti-Bot and Auto Ban Protection"):
    def __init__(self, bot):
        self.bot = bot

    async def send_alert(self, guild, title, description):
        """Send alert to log channel"""
        try:
            config = getConfig(guild.id)
            log_channel_id = config.get('logChannel', None)
            
            if log_channel_id and log_channel_id != 1:
                log_channel = guild.get_channel(log_channel_id)
                if log_channel:
                    embed = discord.Embed(
                        title=f"🚨 {title}",
                        description=description,
                        color=discord.Color.red(),
                        timestamp=datetime.now()
                    )
                    await log_channel.send(embed=embed)
        except:
            pass

    @commands.Cog.listener()
    async def on_member_join(self, member):
        """Detect when a suspicious bot joins"""
        if member.bot:
            try:
                # Check if bot was added by someone
                async for entry in member.guild.audit_logs(action=discord.AuditLogAction.bot_add, limit=1):
                    if entry.target == member and entry.user:
                        # Ban the bot immediately
                        try:
                            await member.ban(reason="Suspicious bot detected - Auto banned by protection system")
                            await self.send_alert(
                                member.guild,
                                "Bot Detected and Banned",
                                f"🤖 **{member.name}** (ID: {member.id}) was banned automatically.\n"
                                f"Added by: {entry.user.mention} ({entry.user.name}#{entry.user.discriminator})\n"
                                f"Reason: Suspicious bot detected"
                            )
                        except:
                            pass
            except:
                pass

    @commands.Cog.listener()
    async def on_member_ban(self, guild, user):
        """Detect if someone tries to ban the bot or important members"""
        try:
            # Get who did the ban
            async for entry in guild.audit_logs(action=discord.AuditLogAction.ban, limit=1):
                if entry.target == user:
                    # If main bot was banned, ban the banisher
                    if user == self.bot.user:
                        try:
                            await guild.ban(entry.user, reason="Attempted to ban protection bot - Auto banned")
                            await self.send_alert(
                                guild,
                                "Bot Ban Attempt Detected",
                                f"🚫 **{entry.user.name}** ({entry.user.mention}) tried to ban the protection bot.\n"
                                f"Action: **Auto-banned** for attempting sabotage"
                            )
                        except:
                            pass
                    # If admin/mod was banned, ban the banisher
                    elif entry.user.guild_permissions.administrator or entry.user.guild_permissions.ban_members:
                        if user.guild_permissions.administrator or user.guild_permissions.ban_members:
                            try:
                                await guild.ban(entry.user, reason="Attempted to ban admin/mod - Auto banned")
                                await self.send_alert(
                                    guild,
                                    "Admin Ban Attempt Detected",
                                    f"🚫 **{entry.user.name}** ({entry.user.mention}) tried to ban **{user.name}** (Admin/Mod).\n"
                                    f"Action: **Auto-banned** for attempting sabotage"
                                )
                            except:
                                pass
        except:
            pass

    @commands.Cog.listener()
    async def on_member_update(self, before, after):
        """Detect if someone removes admin roles"""
        try:
            # Check if admin roles were removed
            removed_roles = set(before.roles) - set(after.roles)
            
            for role in removed_roles:
                if role.permissions.administrator:
                    # Get who did it
                    async for entry in after.guild.audit_logs(action=discord.AuditLogAction.member_role_update, limit=5):
                        if entry.target == after and entry.user:
                            # Ban the person who removed admin
                            try:
                                await after.guild.ban(entry.user, reason="Attempted to remove admin role - Auto banned")
                                await self.send_alert(
                                    after.guild,
                                    "Admin Removal Attempt Detected",
                                    f"🚫 **{entry.user.name}** ({entry.user.mention}) tried to remove admin from **{after.name}**.\n"
                                    f"Action: **Auto-banned** for attempting sabotage"
                                )
                            except:
                                pass
                            break
        except:
            pass

    @commands.command(name='antibot',
                     usage="<on/off>",
                     description="Enable or disable auto-ban for suspicious bots.")
    @commands.has_permissions(administrator=True)
    @commands.cooldown(1, 3, commands.BucketType.member)
    @commands.guild_only()
    async def antibot(self, ctx, status):
        """Toggle anti-bot protection"""
        status = status.lower()
        
        if status == "on":
            config = getConfig(ctx.guild.id)
            config['antiBot'] = True
            updateConfig(ctx.guild.id, config)
            
            embed = discord.Embed(
                title="✅ Anti-Bot Protection Enabled",
                description="Suspicious bots will be automatically banned.",
                color=discord.Color.green()
            )
            await ctx.send(embed=embed)
        
        elif status == "off":
            config = getConfig(ctx.guild.id)
            config['antiBot'] = False
            updateConfig(ctx.guild.id, config)
            
            embed = discord.Embed(
                title="❌ Anti-Bot Protection Disabled",
                description="Anti-bot protection has been disabled.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
        else:
            embed = discord.Embed(
                title="Invalid Argument",
                description="Usage: `?antibot <on/off>`",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)

def setup(bot):
    bot.add_cog(AntiBotCog(bot))

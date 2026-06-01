import discord
from discord.ext import commands, tasks
from datetime import datetime, timedelta
from Tools.utils import getConfig, updateConfig
import json

class AntiRaidCog(commands.Cog, name="Anti-Raid and Anti-Nuke Protection"):
    def __init__(self, bot):
        self.bot = bot
        self.raid_tracking = {}  # Track actions per guild
        self.raid_threshold = 5  # Actions in 10 seconds = raid
        self.raid_cooldown = 10  # seconds
        
    def get_raid_data(self, guild_id):
        if guild_id not in self.raid_tracking:
            self.raid_tracking[guild_id] = {
                'channels_deleted': 0,
                'roles_deleted': 0,
                'members_banned': 0,
                'webhooks_created': 0,
                'last_action': datetime.now()
            }
        return self.raid_tracking[guild_id]

    async def send_alert(self, guild, title, description):
        """Send alert to log channel if configured"""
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
    async def on_guild_channel_delete(self, channel):
        """Detect channel deletion (potential nuke)"""
        raid_data = self.get_raid_data(channel.guild.id)
        raid_data['channels_deleted'] += 1
        raid_data['last_action'] = datetime.now()
        
        if raid_data['channels_deleted'] >= self.raid_threshold:
            await self.send_alert(
                channel.guild,
                "Potential Channel Nuke Detected",
                f"⚠️ {raid_data['channels_deleted']} channels deleted in {self.raid_cooldown} seconds!\n"
                f"Channel: {channel.name} (ID: {channel.id})"
            )
            # Reset counter
            raid_data['channels_deleted'] = 0

    @commands.Cog.listener()
    async def on_guild_role_delete(self, role):
        """Detect role deletion (potential nuke)"""
        raid_data = self.get_raid_data(role.guild.id)
        raid_data['roles_deleted'] += 1
        raid_data['last_action'] = datetime.now()
        
        if raid_data['roles_deleted'] >= self.raid_threshold:
            await self.send_alert(
                role.guild,
                "Potential Role Nuke Detected",
                f"⚠️ {raid_data['roles_deleted']} roles deleted in {self.raid_cooldown} seconds!\n"
                f"Role: {role.name} (ID: {role.id})"
            )
            # Reset counter
            raid_data['roles_deleted'] = 0

    @commands.Cog.listener()
    async def on_member_remove(self, member):
        """Detect mass bans/kicks"""
        guild = member.guild
        raid_data = self.get_raid_data(guild.id)
        raid_data['members_banned'] += 1
        raid_data['last_action'] = datetime.now()
        
        if raid_data['members_banned'] >= self.raid_threshold:
            await self.send_alert(
                guild,
                "Potential Mass Ban/Kick Detected",
                f"⚠️ {raid_data['members_banned']} members removed in {self.raid_cooldown} seconds!\n"
                f"Member: {member.name}#{member.discriminator} (ID: {member.id})"
            )
            # Reset counter
            raid_data['members_banned'] = 0

    @commands.Cog.listener()
    async def on_webhooks_update(self, channel):
        """Detect webhook creation (potential raid)"""
        try:
            raid_data = self.get_raid_data(channel.guild.id)
            webhooks = await channel.webhooks()
            
            if len(webhooks) > 5:  # Suspicious number of webhooks
                raid_data['webhooks_created'] += 1
                await self.send_alert(
                    channel.guild,
                    "Suspicious Webhook Activity",
                    f"⚠️ {len(webhooks)} webhooks detected in {channel.mention}\n"
                    f"This could indicate spam or malicious activity."
                )
        except:
            pass

    @commands.command(name='antiraid', 
                     usage="<on/off>",
                     description="Enable or disable anti-raid protection.")
    @commands.has_permissions(administrator=True)
    @commands.cooldown(1, 3, commands.BucketType.member)
    @commands.guild_only()
    async def antiraid(self, ctx, status):
        """Toggle anti-raid protection"""
        status = status.lower()
        
        if status == "on":
            config = getConfig(ctx.guild.id)
            config['antiRaid'] = True
            updateConfig(ctx.guild.id, config)
            
            embed = discord.Embed(
                title="✅ Anti-Raid Protection Enabled",
                description="The server is now protected against raids and nukes.",
                color=discord.Color.green()
            )
            await ctx.send(embed=embed)
        
        elif status == "off":
            config = getConfig(ctx.guild.id)
            config['antiRaid'] = False
            updateConfig(ctx.guild.id, config)
            
            embed = discord.Embed(
                title="❌ Anti-Raid Protection Disabled",
                description="Anti-raid protection has been disabled.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
        else:
            embed = discord.Embed(
                title="Invalid Argument",
                description="Usage: `?antiraid <on/off>`",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)

    @commands.command(name='raidstatus',
                     description="View current raid status.")
    @commands.has_permissions(administrator=True)
    @commands.cooldown(1, 3, commands.BucketType.member)
    @commands.guild_only()
    async def raidstatus(self, ctx):
        """Check raid status"""
        raid_data = self.get_raid_data(ctx.guild.id)
        config = getConfig(ctx.guild.id)
        
        status = "🟢 Enabled" if config.get('antiRaid', True) else "🔴 Disabled"
        
        embed = discord.Embed(
            title="Anti-Raid Status",
            description=f"Protection Status: {status}",
            color=discord.Color.blue()
        )
        embed.add_field(name="Channels Deleted", value=str(raid_data['channels_deleted']), inline=True)
        embed.add_field(name="Roles Deleted", value=str(raid_data['roles_deleted']), inline=True)
        embed.add_field(name="Members Removed", value=str(raid_data['members_banned']), inline=True)
        embed.add_field(name="Suspicious Webhooks", value=str(raid_data['webhooks_created']), inline=True)
        embed.add_field(name="Last Action", value=raid_data['last_action'].strftime("%Y-%m-%d %H:%M:%S"), inline=False)
        
        await ctx.send(embed=embed)

    @tasks.loop(seconds=10)
    async def reset_raid_counters(self):
        """Reset raid counters every 10 seconds"""
        current_time = datetime.now()
        for guild_id in list(self.raid_tracking.keys()):
            raid_data = self.raid_tracking[guild_id]
            if (current_time - raid_data['last_action']).total_seconds() > self.raid_cooldown:
                raid_data['channels_deleted'] = 0
                raid_data['roles_deleted'] = 0
                raid_data['members_banned'] = 0
                raid_data['webhooks_created'] = 0

    @reset_raid_counters.before_loop
    async def before_reset(self):
        await self.bot.wait_until_ready()

def setup(bot):
    bot.add_cog(AntiRaidCog(bot))

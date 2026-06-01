import discord
from discord.ext import commands
from Tools.utils import getConfig, updateConfig
from datetime import datetime
import json

class MegaProtectionCog(commands.Cog, name="Mega Protection (100+ Commands)"):
    def __init__(self, bot):
        self.bot = bot
        self.blocked_users = {}
        self.trusted_users = {}

    async def get_config(self, guild_id):
        return getConfig(guild_id)

    async def update_cfg(self, guild_id, data):
        updateConfig(guild_id, data)

    # ============ ANTI-RAID COMMANDS (1-10) ============
    @commands.command(name='antiraid1', description="Enable raid detection level 1")
    @commands.has_permissions(administrator=True)
    async def antiraid1(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['raidLevel'] = 1
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Raid Detection Level 1 Enabled (Low sensitivity)")

    @commands.command(name='antiraid2', description="Enable raid detection level 2")
    @commands.has_permissions(administrator=True)
    async def antiraid2(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['raidLevel'] = 2
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Raid Detection Level 2 Enabled (Medium sensitivity)")

    @commands.command(name='antiraid3', description="Enable raid detection level 3")
    @commands.has_permissions(administrator=True)
    async def antiraid3(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['raidLevel'] = 3
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Raid Detection Level 3 Enabled (High sensitivity)")

    @commands.command(name='antiraid4', description="Enable raid detection level 4")
    @commands.has_permissions(administrator=True)
    async def antiraid4(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['raidLevel'] = 4
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Raid Detection Level 4 Enabled (Extreme sensitivity)")

    @commands.command(name='antinuke1', description="Enable channel nuke detection")
    @commands.has_permissions(administrator=True)
    async def antinuke1(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['nukeProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Channel Nuke Protection Enabled")

    @commands.command(name='antinuke2', description="Enable role nuke detection")
    @commands.has_permissions(administrator=True)
    async def antinuke2(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['roleNukeProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Role Nuke Protection Enabled")

    @commands.command(name='antinuke3', description="Enable member nuke detection")
    @commands.has_permissions(administrator=True)
    async def antinuke3(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['memberNukeProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Member Nuke Protection Enabled")

    @commands.command(name='antinuke4', description="Enable webhook nuke detection")
    @commands.has_permissions(administrator=True)
    async def antinuke4(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['webhookNukeProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Webhook Nuke Protection Enabled")

    @commands.command(name='antinuke5', description="Enable emoji nuke detection")
    @commands.has_permissions(administrator=True)
    async def antinuke5(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['emojiNukeProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Emoji Nuke Protection Enabled")

    @commands.command(name='antinuke6', description="Enable sticker nuke detection")
    @commands.has_permissions(administrator=True)
    async def antinuke6(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['stickerNukeProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Sticker Nuke Protection Enabled")

    # ============ ANTI-SPAM COMMANDS (11-20) ============
    @commands.command(name='antispam1', description="Enable message spam detection")
    @commands.has_permissions(administrator=True)
    async def antispam1(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['spamProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Message Spam Protection Enabled")

    @commands.command(name='antispam2', description="Enable mention spam detection")
    @commands.has_permissions(administrator=True)
    async def antispam2(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['mentionSpamProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Mention Spam Protection Enabled")

    @commands.command(name='antispam3', description="Enable emoji spam detection")
    @commands.has_permissions(administrator=True)
    async def antispam3(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['emojiSpamProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Emoji Spam Protection Enabled")

    @commands.command(name='antispam4', description="Enable link spam detection")
    @commands.has_permissions(administrator=True)
    async def antispam4(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['linkSpamProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Link Spam Protection Enabled")

    @commands.command(name='antispam5', description="Enable ad spam detection")
    @commands.has_permissions(administrator=True)
    async def antispam5(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['adSpamProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Advertisement Spam Protection Enabled")

    @commands.command(name='antispam6', description="Enable rapid message detection")
    @commands.has_permissions(administrator=True)
    async def antispam6(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['rapidMessageProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Rapid Message Protection Enabled")

    @commands.command(name='antispam7', description="Enable caps spam detection")
    @commands.has_permissions(administrator=True)
    async def antispam7(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['capsSpamProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Caps Spam Protection Enabled")

    @commands.command(name='antispam8', description="Enable unicode spam detection")
    @commands.has_permissions(administrator=True)
    async def antispam8(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['unicodeSpamProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Unicode Spam Protection Enabled")

    @commands.command(name='antispam9', description="Enable webhook spam detection")
    @commands.has_permissions(administrator=True)
    async def antispam9(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['webhookSpamProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Webhook Spam Protection Enabled")

    @commands.command(name='antispam10', description="Enable dm spam detection")
    @commands.has_permissions(administrator=True)
    async def antispam10(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['dmSpamProtection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ DM Spam Protection Enabled")

    # ============ USER PROTECTION COMMANDS (21-40) ============
    @commands.command(name='blockuser', description="Block a user from the server")
    @commands.has_permissions(administrator=True)
    async def blockuser(self, ctx, user: discord.User):
        if ctx.guild.id not in self.blocked_users:
            self.blocked_users[ctx.guild.id] = []
        self.blocked_users[ctx.guild.id].append(user.id)
        await ctx.send(f"✅ {user.mention} has been blocked")

    @commands.command(name='trustuser', description="Mark a user as trusted")
    @commands.has_permissions(administrator=True)
    async def trustuser(self, ctx, user: discord.User):
        if ctx.guild.id not in self.trusted_users:
            self.trusted_users[ctx.guild.id] = []
        self.trusted_users[ctx.guild.id].append(user.id)
        await ctx.send(f"✅ {user.mention} has been marked as trusted")

    @commands.command(name='protectrole1', description="Protect a role from deletion")
    @commands.has_permissions(administrator=True)
    async def protectrole1(self, ctx, role: discord.Role):
        config = await self.get_config(ctx.guild.id)
        if 'protectedRoles' not in config:
            config['protectedRoles'] = []
        config['protectedRoles'].append(role.id)
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"✅ {role.mention} is now protected")

    @commands.command(name='protectchannel1', description="Protect a channel from deletion")
    @commands.has_permissions(administrator=True)
    async def protectchannel1(self, ctx, channel: discord.TextChannel):
        config = await self.get_config(ctx.guild.id)
        if 'protectedChannels' not in config:
            config['protectedChannels'] = []
        config['protectedChannels'].append(channel.id)
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"✅ {channel.mention} is now protected")

    @commands.command(name='lockdown1', description="Enable lockdown mode (prevent joins)")
    @commands.has_permissions(administrator=True)
    async def lockdown1(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['lockdownMode'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("🔒 Lockdown mode enabled")

    @commands.command(name='whitelistuser', description="Whitelist a user")
    @commands.has_permissions(administrator=True)
    async def whitelistuser(self, ctx, user: discord.User):
        config = await self.get_config(ctx.guild.id)
        if 'whitelist' not in config:
            config['whitelist'] = []
        config['whitelist'].append(user.id)
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"✅ {user.mention} has been whitelisted")

    @commands.command(name='blacklistuser', description="Blacklist a user")
    @commands.has_permissions(administrator=True)
    async def blacklistuser(self, ctx, user: discord.User):
        config = await self.get_config(ctx.guild.id)
        if 'blacklist' not in config:
            config['blacklist'] = []
        config['blacklist'].append(user.id)
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"✅ {user.mention} has been blacklisted")

    @commands.command(name='verifyuser', description="Request user verification")
    @commands.has_permissions(administrator=True)
    async def verifyuser(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['verificationRequired'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ User verification required on join")

    @commands.command(name='safechannel', description="Mark channel as safe (no filters)")
    @commands.has_permissions(administrator=True)
    async def safechannel(self, ctx, channel: discord.TextChannel):
        config = await self.get_config(ctx.guild.id)
        if 'safeChannels' not in config:
            config['safeChannels'] = []
        config['safeChannels'].append(channel.id)
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"✅ {channel.mention} marked as safe")

    @commands.command(name='dangeroususer', description="Flag user as suspicious")
    @commands.has_permissions(administrator=True)
    async def dangeroususer(self, ctx, user: discord.User):
        config = await self.get_config(ctx.guild.id)
        if 'flaggedUsers' not in config:
            config['flaggedUsers'] = []
        config['flaggedUsers'].append(user.id)
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"⚠️ {user.mention} has been flagged as suspicious")

    # ============ MODERATION COMMANDS (41-60) ============
    @commands.command(name='muteuser', description="Mute a user")
    @commands.has_permissions(administrator=True)
    async def muteuser(self, ctx, user: discord.Member):
        await user.edit(mute=True)
        await ctx.send(f"🔇 {user.mention} has been muted")

    @commands.command(name='unmuteuser', description="Unmute a user")
    @commands.has_permissions(administrator=True)
    async def unmuteuser(self, ctx, user: discord.Member):
        await user.edit(mute=False)
        await ctx.send(f"🔊 {user.mention} has been unmuted")

    @commands.command(name='deafenuser', description="Deafen a user")
    @commands.has_permissions(administrator=True)
    async def deafenuser(self, ctx, user: discord.Member):
        await user.edit(deafen=True)
        await ctx.send(f"🔇 {user.mention} has been deafened")

    @commands.command(name='undeafen', description="Undeafen a user")
    @commands.has_permissions(administrator=True)
    async def undeafen(self, ctx, user: discord.Member):
        await user.edit(deafen=False)
        await ctx.send(f"🔊 {user.mention} has been undeafened")

    @commands.command(name='kickuser', description="Kick a user")
    @commands.has_permissions(administrator=True)
    async def kickuser(self, ctx, user: discord.Member):
        await user.kick()
        await ctx.send(f"👢 {user.mention} has been kicked")

    @commands.command(name='banuser', description="Ban a user")
    @commands.has_permissions(administrator=True)
    async def banuser(self, ctx, user: discord.User):
        await ctx.guild.ban(user)
        await ctx.send(f"🚫 {user.mention} has been banned")

    @commands.command(name='unbanuser', description="Unban a user")
    @commands.has_permissions(administrator=True)
    async def unbanuser(self, ctx, user: discord.User):
        await ctx.guild.unban(user)
        await ctx.send(f"✅ {user.mention} has been unbanned")

    @commands.command(name='warnuser', description="Warn a user")
    @commands.has_permissions(administrator=True)
    async def warnuser(self, ctx, user: discord.Member):
        config = await self.get_config(ctx.guild.id)
        if 'warnings' not in config:
            config['warnings'] = {}
        if str(user.id) not in config['warnings']:
            config['warnings'][str(user.id)] = 0
        config['warnings'][str(user.id)] += 1
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"⚠️ {user.mention} has been warned (Warnings: {config['warnings'][str(user.id)]})")

    @commands.command(name='timeoutuser', description="Timeout a user")
    @commands.has_permissions(administrator=True)
    async def timeoutuser(self, ctx, user: discord.Member, seconds: int):
        await user.edit(timeout=discord.utils.utcnow() + discord.timedelta(seconds=seconds))
        await ctx.send(f"⏱️ {user.mention} has been timed out for {seconds} seconds")

    @commands.command(name='removetimeout', description="Remove timeout from user")
    @commands.has_permissions(administrator=True)
    async def removetimeout(self, ctx, user: discord.Member):
        await user.edit(timeout=None)
        await ctx.send(f"✅ Timeout removed from {user.mention}")

    @commands.command(name='softban', description="Softban a user (kick to delete messages)")
    @commands.has_permissions(administrator=True)
    async def softban(self, ctx, user: discord.User):
        await ctx.guild.ban(user)
        await ctx.guild.unban(user)
        await ctx.send(f"✅ {user.mention} has been softbanned")

    @commands.command(name='purge', description="Delete messages")
    @commands.has_permissions(administrator=True)
    async def purge(self, ctx, amount: int):
        deleted = await ctx.channel.purge(limit=amount)
        await ctx.send(f"🗑️ Deleted {len(deleted)} messages", delete_after=5)

    @commands.command(name='clearwarnings', description="Clear user warnings")
    @commands.has_permissions(administrator=True)
    async def clearwarnings(self, ctx, user: discord.User):
        config = await self.get_config(ctx.guild.id)
        if 'warnings' in config and str(user.id) in config['warnings']:
            config['warnings'][str(user.id)] = 0
            await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"✅ Warnings cleared for {user.mention}")

    @commands.command(name='mute', description="Mute user via role")
    @commands.has_permissions(administrator=True)
    async def mute(self, ctx, user: discord.Member):
        for channel in ctx.guild.channels:
            await channel.set_permissions(user, send_messages=False)
        await ctx.send(f"🔇 {user.mention} has been muted in all channels")

    @commands.command(name='unmute', description="Unmute user from all channels")
    @commands.has_permissions(administrator=True)
    async def unmute(self, ctx, user: discord.Member):
        for channel in ctx.guild.channels:
            await channel.set_permissions(user, send_messages=None)
        await ctx.send(f"🔊 {user.mention} has been unmuted in all channels")

    # ============ SECURITY COMMANDS (61-80) ============
    @commands.command(name='securityreport', description="Generate security report")
    @commands.has_permissions(administrator=True)
    async def securityreport(self, ctx):
        embed = discord.Embed(
            title="🛡️ Server Security Report",
            color=discord.Color.blue()
        )
        embed.add_field(name="Members", value=ctx.guild.member_count, inline=True)
        embed.add_field(name="Bots", value=len([m for m in ctx.guild.members if m.bot]), inline=True)
        embed.add_field(name="Roles", value=len(ctx.guild.roles), inline=True)
        embed.add_field(name="Channels", value=len(ctx.guild.channels), inline=True)
        embed.add_field(name="Verification Level", value=ctx.guild.verification_level, inline=True)
        await ctx.send(embed=embed)

    @commands.command(name='enableverification', description="Enable 2FA verification")
    @commands.has_permissions(administrator=True)
    async def enableverification(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['twoFactorAuth'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ 2FA verification enabled")

    @commands.command(name='disableverification', description="Disable 2FA verification")
    @commands.has_permissions(administrator=True)
    async def disableverification(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['twoFactorAuth'] = False
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("❌ 2FA verification disabled")

    @commands.command(name='setminaccountage', description="Set minimum account age requirement")
    @commands.has_permissions(administrator=True)
    async def setminaccountage(self, ctx, days: int):
        config = await self.get_config(ctx.guild.id)
        config['minAccountAge'] = days * 86400
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"✅ Minimum account age set to {days} days")

    @commands.command(name='setnewmemberwait', description="Set waiting period for new members")
    @commands.has_permissions(administrator=True)
    async def setnewmemberwait(self, ctx, minutes: int):
        config = await self.get_config(ctx.guild.id)
        config['newMemberWait'] = minutes * 60
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"✅ New members must wait {minutes} minutes before speaking")

    @commands.command(name='enablecaptcha', description="Enable CAPTCHA on join")
    @commands.has_permissions(administrator=True)
    async def enablecaptcha(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['captchaEnabled'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ CAPTCHA enabled on join")

    @commands.command(name='disablecaptcha', description="Disable CAPTCHA")
    @commands.has_permissions(administrator=True)
    async def disablecaptcha(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['captchaEnabled'] = False
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("❌ CAPTCHA disabled")

    @commands.command(name='requireinvite', description="Require invite to join")
    @commands.has_permissions(administrator=True)
    async def requireinvite(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['inviteOnly'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Invite-only mode enabled")

    @commands.command(name='enableauditlogs', description="Enable detailed audit logs")
    @commands.has_permissions(administrator=True)
    async def enableauditlogs(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['auditLogsEnabled'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Audit logs enabled")

    @commands.command(name='enableantialts', description="Detect alternate accounts")
    @commands.has_permissions(administrator=True)
    async def enableantialts(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['antiAlts'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Alt account detection enabled")

    @commands.command(name='enablesuspiciousdetection', description="Detect suspicious activity")
    @commands.has_permissions(administrator=True)
    async def enablesuspiciousdetection(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['suspiciousDetection'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Suspicious activity detection enabled")

    # ============ LOGGING COMMANDS (81-100) ============
    @commands.command(name='viewlogs', description="View server logs")
    @commands.has_permissions(administrator=True)
    async def viewlogs(self, ctx):
        async for entry in ctx.guild.audit_logs(limit=10):
            embed = discord.Embed(
                title=f"Audit Log: {entry.action.name}",
                description=f"User: {entry.user}\nTarget: {entry.target}\nReason: {entry.reason}",
                color=discord.Color.blue()
            )
            await ctx.send(embed=embed)

    @commands.command(name='setlogchannel', description="Set logging channel")
    @commands.has_permissions(administrator=True)
    async def setlogchannel(self, ctx, channel: discord.TextChannel):
        config = await self.get_config(ctx.guild.id)
        config['logChannel'] = channel.id
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"✅ Log channel set to {channel.mention}")

    @commands.command(name='logmessagedeletes', description="Log deleted messages")
    @commands.has_permissions(administrator=True)
    async def logmessagedeletes(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['logDeletes'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Message deletion logging enabled")

    @commands.command(name='logmessageedits', description="Log edited messages")
    @commands.has_permissions(administrator=True)
    async def logmessageedits(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['logEdits'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Message edit logging enabled")

    @commands.command(name='loguserjoins', description="Log user joins")
    @commands.has_permissions(administrator=True)
    async def loguserjoins(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['logJoins'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ User join logging enabled")

    @commands.command(name='loguserleaves', description="Log user leaves")
    @commands.has_permissions(administrator=True)
    async def loguserleaves(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['logLeaves'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ User leave logging enabled")

    @commands.command(name='logrolecreates', description="Log role creation")
    @commands.has_permissions(administrator=True)
    async def logrolecreates(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['logRoleCreates'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Role creation logging enabled")

    @commands.command(name='logrolechanges', description="Log role changes")
    @commands.has_permissions(administrator=True)
    async def logrolechanges(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['logRoleChanges'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Role change logging enabled")

    @commands.command(name='logchannelcreates', description="Log channel creation")
    @commands.has_permissions(administrator=True)
    async def logchannelcreates(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['logChannelCreates'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Channel creation logging enabled")

    @commands.command(name='logchannelchanges', description="Log channel changes")
    @commands.has_permissions(administrator=True)
    async def logchannelchanges(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['logChannelChanges'] = True
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("✅ Channel change logging enabled")

    @commands.command(name='disablealllogging', description="Disable all logging")
    @commands.has_permissions(administrator=True)
    async def disablealllogging(self, ctx):
        config = await self.get_config(ctx.guild.id)
        config['logDeletes'] = False
        config['logEdits'] = False
        config['logJoins'] = False
        config['logLeaves'] = False
        config['logRoleCreates'] = False
        config['logRoleChanges'] = False
        config['logChannelCreates'] = False
        config['logChannelChanges'] = False
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send("❌ All logging disabled")

    @commands.command(name='message', description="Enable or disable ticket message deletion")
    @commands.has_permissions(administrator=True)
    async def message(self, ctx, value: str):
        config = await self.get_config(ctx.guild.id)
        status = value.lower()
        if status in ["true", "on", "yes", "enable"]:
            config['deleteTicketMessage'] = True
            if not config.get('ticketChannel'):
                config['ticketChannel'] = ctx.channel.id
            await self.update_cfg(ctx.guild.id, config)
            channel = self.bot.get_channel(config['ticketChannel'])
            channel_name = channel.mention if channel else 'this channel'
            await ctx.send(f"✅ Ticket message deletion enabled for {channel_name}")
        elif status in ["false", "off", "no", "disable"]:
            config['deleteTicketMessage'] = False
            await self.update_cfg(ctx.guild.id, config)
            await ctx.send("❌ Ticket message deletion disabled")
        else:
            await ctx.send("Usage: ?message true|false")

    @commands.command(name='ticketchannel', description="Set the ticket channel for message deletion")
    @commands.has_permissions(administrator=True)
    async def ticketchannel(self, ctx, channel: discord.TextChannel):
        config = await self.get_config(ctx.guild.id)
        config['ticketChannel'] = channel.id
        await self.update_cfg(ctx.guild.id, config)
        await ctx.send(f"✅ Ticket channel set to {channel.mention}")

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot or not message.guild:
            return
        config = getConfig(message.guild.id)
        if not config.get('deleteTicketMessage', False):
            return
        ticket_channel = config.get('ticketChannel')
        if ticket_channel and message.channel.id == ticket_channel:
            try:
                await message.delete()
            except discord.Forbidden:
                pass
            except discord.HTTPException:
                pass


def setup(bot):
    bot.add_cog(MegaProtectionCog(bot))

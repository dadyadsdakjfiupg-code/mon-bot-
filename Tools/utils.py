import json

def getConfig(guildID):
    with open("config.json", "r") as config:
        data = json.load(config)

    guild_key = str(guildID)
    defaultConfig = {
        "prefix": "?",
        "language": "en-US",
        "antiProfanity": True,
        "antiNudity": True,
        "antiSpam": True,
        "allowSpam": [],
        "captcha": False,
        "captchaChannel": False,
        "logChannel": 1,
        "temporaryRole": 1,
        "roleGivenAfterCaptcha": False,
        "deleteTicketMessage": False,
        "ticketChannel": None,
        "minAccountDate": 86400
    }

    guilds = data.setdefault("guilds", {})
    if guild_key not in guilds:
        guilds[guild_key] = defaultConfig
        updateConfig(guildID, defaultConfig)
        return defaultConfig

    guild_config = guilds[guild_key]
    updated = False
    for key, value in defaultConfig.items():
        if key not in guild_config:
            guild_config[key] = value
            updated = True

    if updated:
        updateConfig(guildID, guild_config)

    return guild_config

def updateConfig(guildID, data):
    with open("config.json", "r") as config:
        config = json.load(config)
    config["guilds"][str(guildID)] = data
    newdata = json.dumps(config, indent=4, ensure_ascii=False)
    with open("config.json", "w") as config:
        config.write(newdata)

async def getGuildPrefix(bot, message):
    if not message.guild:   
        return "?"
    else:
        config = getConfig(message.guild.id)
        return config["prefix"]
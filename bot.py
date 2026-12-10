import os
import discord, random, utils
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv(override=False)
TOKEN =  os.getenv("DISCORD_TOKEN")

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="$", intents=intents)

@bot.event
async def on_ready():
    """Runs on client start"""
    print(f"Logged in as {bot.user}")


async def setup_hook():
    
    await bot.load_extension("cogs.simple_cogs")
    await bot.tree.sync()

bot.setup_hook = setup_hook
bot.run(TOKEN)
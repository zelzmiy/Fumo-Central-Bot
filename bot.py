""" A discord bot for the fumo-central server, much of this code was initially based on:
    https://fallendeity.github.io/discord.py-masterclass/creating-a-bot/
    Thank you very much for this extremely useful resource!
"""

import os
import logging, traceback
import typing

import discord
from discord.ext import commands


class FlandreScarlet(commands.Bot):

    def __init__(self, guild_id: int, ext_dir):
        """Initializes the bot"""
        
        self.__guild_id = guild_id
        self.__ext_dir = ext_dir
        self.logger = logging.getLogger(self.__class__.__name__)
        
        intents = discord.Intents.all()
        super().__init__(command_prefix="$", intents=intents)

    async def on_ready(self):
        """Runs on client start"""
        print(f"Logged in as {self.user}")

    async def setup_hook(self):
        self.guild = self.get_guild(self.__guild_id)
        await self._load_extensions()
        await self.tree.sync()

    async def _load_extensions(self) -> None:
        if not os.path.isdir(self.__ext_dir):
            self.logger.error(f"Extension directory {self.__ext_dir} does not exist.")
            return
        for filename in os.listdir(self.__ext_dir):
            if filename.endswith(".py") and not filename.startswith("_"):
                try:
                    await self.load_extension(f"{self.__ext_dir}.{filename[:-3]}")
                    self.logger.info(f"Loaded extension {filename[:-3]}")
                except commands.ExtensionError:
                    self.logger.error(
                        f"Failed to load extension {filename[:-3]}\n{traceback.format_exc()}"
                    )

    @property
    def user(self) -> discord.ClientUser:
        assert super().user
        return typing.cast(discord.ClientUser, super().user)

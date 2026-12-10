from discord.ext import commands
from discord import app_commands
import random, discord, utils

class SimpleCog(commands.Cog):
    
    def __init__(self, bot: commands.Bot):
        self.bot = bot
    
    @app_commands.command()
    async def color_me(self, inter: discord.Interaction, 
                   red:     app_commands.Range[int, 0,255],
                   green:   app_commands.Range[int, 0,255],
                   blue:    app_commands.Range[int, 0,255], 
                   ):
        """Colors you!

        Args:
            red (app_commands.Range[int, 0,255]): The Red Value! (0-255)
            green (app_commands.Range[int, 0,255]): The Green Value! (0-255)
            blue (app_commands.Range[int, 0,255]): The Blue Value! (0-255)
        """
        
        if(random.randint(0, 999) < 6):
            inter.response.send_message("A Horse Walks Into A Bar", ephemeral=True)
            return
        
        color = (red << 16) + (green << 8) + (blue)
        if inter.user.name in [x.name for x in inter.user.roles]:
            if inter.user.top_role.name != inter.user.name:
                await inter.response.send_message(f"I can't color you, You have a higher role than your color role (usually because you're a moderator) :(", ephemeral=True)
                return
            
            await inter.user.top_role.edit(color=color)
        
        else:
            new_role = await inter.guild.create_role(
                name=inter.user.name,
                reason="automated color role",
                color=color,
                mentionable=False)
            
            await inter.user.add_roles(new_role, reason="automated color role")
            
            if inter.user.top_role.name != inter.user.name:
                await inter.response.send_message(f"I tried to color you, but i couldn't (usually because you're a moderator). if you ever lose moderator status, you'll be {utils.color_hex(red, green, blue)} :(", ephemeral=True)
                return
            
            
        await inter.response.send_message(f"You are now {utils.color_hex(red, green, blue)}", ephemeral=True)


async def setup(bot: commands.Bot):
    await bot.add_cog(SimpleCog(bot))
    print("Simple Cogs Loaded!")
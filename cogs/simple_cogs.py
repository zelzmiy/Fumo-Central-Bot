from discord.ext import commands
from discord import app_commands
from bot import FlandreScarlet
import utilities.color_utils as color_utils
import discord.colour
import random, discord

class SimpleCog(commands.Cog):
    
    def __init__(self, bot: FlandreScarlet):
        self.bot = bot
        self.colors_list = self.load_colors()
    
    @app_commands.command()
    async def color_me(self, inter: discord.Interaction, 
                   red:     app_commands.Range[int, 0,255],
                   green:   app_commands.Range[int, 0,255],
                   blue:    app_commands.Range[int, 0,255], 
                   ):
        """Colors you! *the nearest x11 color

        Args:
            red (app_commands.Range[int, 0,255]): The Red Value! (0-255)
            green (app_commands.Range[int, 0,255]): The Green Value! (0-255)
            blue (app_commands.Range[int, 0,255]): The Blue Value! (0-255)
        """
         
        if(random.randint(0, 999) < 6):
            inter.response.send_message("A Horse Walks Into A Bar", ephemeral=True)
            return
        
        # i am evil zelzmiy and this is my evil evil code, it's a mess and i'm sorry
        color = color_utils.get_closest_color(self.colors_list, [red, green, blue])
        color_tuple = color_utils.hex_to_color(color["color"])
        (r, g , b) = color_tuple
        color_int = (r << 16) + (g << 8) + (b)
        if (color["name"] in [x.name for x in inter.guild.roles]):
            print(f"reversed roles: {inter.user.roles.__reversed__()}")
            for role in inter.user.roles.__reversed__():
                # remove top roles that aren't the default color, aka mod roles
                if(role.colour != discord.Color.default()):
                    print(f"removing role meow meow {role}")
                    await inter.user.remove_roles(role)
                    break
            
            for role in inter.guild.roles:
                if(role.name == color["name"]):
                    await inter.user.add_roles(role)
                    break
        else:
            new_role = await inter.guild.create_role(
                name=color["name"],
                reason="automated color role",
                color=color_int,
                mentionable=False)
            
            await inter.user.add_roles(new_role, reason="automated color role")
             
        await inter.response.send_message(f"You are now {color["name"]}", ephemeral=True)

    @app_commands.command()
    async def print_colors(self, inter: discord.Interaction, index: int):
        await inter.response.send_message(f"{self.colors_list[index]}", ephemeral=True)
    
    def load_colors(self):
        """Loads all colors as an array from file"""
        colors = []
        lines = []
        
        with open("data/x11_colors.csv") as x11:
            lines.extend(x11.readlines())
        
        with open("data/custom_colors.csv") as custom:
            lines.extend(custom.readlines())
            
        for line in [x.removesuffix("\n") for x in lines]:
            split = line.split(",")
            colors.append({"name": split[0], "color": split[1]})
                
        return colors
        

async def setup(bot: commands.Bot):
    await bot.add_cog(SimpleCog(bot))
    print("Simple Cogs Loaded!")
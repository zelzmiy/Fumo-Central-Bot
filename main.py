import os
from bot import FlandreScarlet
from dotenv import load_dotenv

load_dotenv(override=False)    

TOKEN =  os.getenv("DISCORD_TOKEN")
GUILD_ID = 1510747081025786097
COGS_DIR = "cogs"
    
def main():
    bot = FlandreScarlet(GUILD_ID, COGS_DIR)

    bot.run(TOKEN)
    
    
if __name__ == "__main__":
    main()
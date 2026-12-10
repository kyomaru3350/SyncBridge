import discord
import asyncio
import os

from discord.ext import commands
from Shared.envGet import BOT_TOKEN

intents = discord.Intents.all()
bot = commands.Bot( command_prefix = '!', intents = intents )

# ----
loaderOrder = [
    'Service',
    'Controller',
    'Event',
    'Command',
    'Ui'
]

async def initFolder():
    try:
        for folder in loaderOrder:
            descendants = os.listdir(folder)
            if descendants:
                for descedant in descendants:
                    if descedant.endswith('.py'):
                        extension = f'{folder}.{descedant[:-3]}'
                        try:
                            await bot.load_extension(extension)

                        except Exception as e:
                            print(f'[ERRO] {extension}: {e}')
                    else:
                        continue
            else:
                continue
                    
    except Exception as e:
        print(f'Erro ao inicializar: {e}')

async def init():
    await initFolder()
    await bot.start(BOT_TOKEN)

if __name__ == '__main__':
    asyncio.run(init())
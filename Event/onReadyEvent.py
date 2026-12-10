from discord.ext import commands

class onReadyEvent(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print(f"{self.bot.user} ligado!")

async def setup(bot):
    await bot.add_cog(onReadyEvent(bot))
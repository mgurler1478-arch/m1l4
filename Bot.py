import discord
from discord.ext import commands, tasks

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)
counter = 0

@tasks.loop(seconds=60)
async def my_background_task():
    global counter
    channel = bot.get_channel(1234567)  # Buraya kendi kanal ID'ni yaz
    if channel:
        counter += 1
        await channel.send(counter)

@my_background_task.before_loop
async def before_my_task():
    await bot.wait_until_ready()

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')
    if not my_background_task.is_running():
        my_background_task.start()

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def add(ctx, left: int, right: int):
    await ctx.send(left + right)

bot.run("Gizli Token Buraya")

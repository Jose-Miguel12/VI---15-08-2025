import discord
from discord.ext import commands
from model import clasificador_aves

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for archivo in ctx.message.attachments:
            nombre_archivo = archivo.filename
            url_archivo = archivo.url
            await archivo.save(f"./img/{nombre_archivo}")
            await ctx.send(f"su imagen se almaceno en: ./img/{url_archivo}")
            class_name, confidence_score = clasificador_aves(f"./img/{nombre_archivo}")
            confidence_score *= 100

            await ctx.send(f"**prediccion:** {class_name} **confianza:** {confidence_score:.2f}%")
    else:
        await ctx.send("No envio ninguna imagen")

bot.run("")
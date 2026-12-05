import os

import discord
from discord.ext import commands


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    await bot.change_presence(
        status=discord.Status.online,
        activity=discord.Game(name="Uma Musume Pretty Derby"),
    )
    print(f"Miyabi online como {bot.user}")


@bot.command(name="ajuda")
async def ajuda(ctx):
    await ctx.send(
        "Oi! Eu sou a Miyabi.\n"
        "Comandos disponiveis:\n"
        "!ajuda - mostra esta ajuda\n"
        "!guia - mostra o guia do bot"
    )


@bot.command(name="guia")
async def guia(ctx):
    await ctx.send(
        "Guia da Miyabi:\n"
        "1. Use !ajuda para ver os comandos.\n"
        "2. Use !guia para rever este guia.\n"
        "Estou online jogando Uma Musume Pretty Derby!"
    )


if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("A variavel de ambiente DISCORD_TOKEN nao esta configurada.")
    bot.run(token)

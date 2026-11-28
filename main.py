import discord
from discord.ext import commands
import os
from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "ZENITHER is Online!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} - ZENITHER ONLINE')
    await bot.change_presence(activity=discord.Game(name="!help | ZENITHER"))

@bot.command()
async def ping(ctx):
    await ctx.send(f'Pong! 🏓 {round(bot.latency * 1000)}ms')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hello {ctx.author.mention}! I am ZENITHER 👑')

@bot.command()
async def help_zenither(ctx):
    await ctx.send("**ZENITHER Commands:**\n`!ping` - Check speed\n`!hello` - Say hello\n`!help_zenither` - This list")

keep_alive()
bot.run(os.environ.get('DISCORD_TOKEN'))

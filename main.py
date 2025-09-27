import discord
import toml
import datetime

now = datetime.datetime.now()
today = now.strftime('[%Y/%m/%d-%H:%M:%S]')

toml_pash = 'config.toml'
toml_data = toml.load(toml_pash)

intents = discord.Intents.all()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'> started bot: {client.user}')
    print('> join server list:')

    for guild in client.guilds:
        print(f'    {guild.name} (ID: {guild.id})')

    print('\n')

@client.event
async def on_message(message):
    if message.author.bot:
        return
    
    if client.user in message.mentions:
        print(f'{today} {message.author} mentioned me in {message.guild} ({message.guild.id})')
        await message.reply(f'{today} bot is online')

client.run(toml_data['token'])
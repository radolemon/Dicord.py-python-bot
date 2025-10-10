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
    print(f'> bot version: {toml_data["version"]}')
    print(f'> discord.py version: {discord.__version__}')
    print('> join server list:')

    for guild in client.guilds:
        print(f'    {guild.name} (ID: {guild.id})')

    await client.change_presence(status=discord.Status.dnd, activity=discord.Game(name=toml_data["activity"]))
    print(f'> change activity:\n    {toml_data["activity"]}')

    print('\n< = = = = = = = = = =  l o g  = = = = = = = = = = >')

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if "現在時刻は？" in message.content:
        print(f'{today} {message.author} send message {message.content} in {message.guild} ({message.guild.id})')
        await message.reply(f"現在時刻は、{now.strftime('%H時%M分')}です。")
        
    elif client.user in message.mentions and "こんにちは" in message.content:
        print(f'{today} {message.author} send message {message.content} in {message.guild} ({message.guild.id})')
        await message.reply(f"Hi！！\nなにか御用がありますか？")

    elif client.user in message.mentions:
        print(f'{today} {message.author} mentioned me in {message.guild} ({message.guild.id})')
        await message.reply(f'{today} bot is online')

client.run(toml_data["token"])

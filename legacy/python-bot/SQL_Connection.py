import discord
from discord.ext import commands
import mysql.connector
from mysql.connector import Error
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

try:
    connection = mysql.connector.connect(host='application-form-db.cesry9a71xly.us-east-2.rds.amazonaws.com',
                                         database='applicationFormDB',
                                         user='admin',
                                         password=os.getenv('DB_PASSWORD'),
                                         port= 3306,
                                         autocommit=True)
    if connection.is_connected():
        db_Info = connection.get_server_info()
        print("Connected to MySQL Server", db_Info)
        cursor = connection.cursor()
        cursor.execute("select database();")
        record = cursor.fetchone()
        print("You're connected to database: ", record)
except Error as e:
    print("Error while connecting to MySQL", e)


@bot.command()
async def embed(ctx):
    embed=discord.Embed(title="Sample Embed", url="https://realdrewdata.medium.com/", description="This is an embed that will show how to build an embed and the different components", color=0xFF5733)
    await ctx.send(embed=embed)
    


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.event
async def on_message(message):
    #if message.author == bot.user:
        #return

    if message.content.startswith('/hello'):
        await message.channel.send('Hey whatsup!!')
        cursor.execute("SELECT * FROM people")
        result = cursor.fetchall()

        for x in result:
            await message.channel.send(x)



    if message.content.startswith('/apply'):
        await message.channel.send('Inserting daniel data')
        cursor.execute("INSERT INTO people VALUES ('Danny', 0, 'male')")

    # Process commands
    await bot.process_commands(message)



bot.run(os.getenv('DISCORD_TOKEN'))


if connection.is_connected():
    cursor.close()
    connection.close()
    print("MySQL connection is closed")

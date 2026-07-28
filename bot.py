import discord
import os
from discord.ext import commands
from bot_logic import time, topic, shades, tool, style, artistas
from bot_logic import sintetizador
# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
bot = commands.Bot(command_prefix="$", intents=intents)


@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')


@bot.command()
async def hello(ctx):
    # 1. Crear el Embed
    embed = discord.Embed(
        title="👋 ¡Hola! Soy tu bot personalizado para inspirarte en el arte.",
        description="Gracias por saludar. ¡Usa `$help` para ver mis comandos!",
        color=discord.Color.blue()
    )
    # 2. Agregar información opcional
    embed.add_field(name="Mi Prefijo", value="`$`", inline=True)
    # 3. Solución: Usar .display_avatar.url para obtener siempre una URL válida
    embed.set_footer(
        text=f"Solicitado por {ctx.author.name}",
        icon_url=ctx.author.display_avatar.url
    )

    # 4. Enviar el Embed
    await ctx.send(embed=embed)
    sintetizador("¡Hola! Soy tu bot personalizado para inspirarte en el arte.")
    sintetizador("Gracias por saludar. ¡Usa $help para ver mis comandos!")
    sintetizador("Mi prefijo es el símbolo de dolar.")


@bot.command()
async def bye(ctx):
    await ctx.send("Goodbye🥲")
    sintetizador("Goodbye")


@bot.command()
async def tiempo(ctx):
    cronos = time()
    await ctx.send(f"Tu tiempo es:{cronos}")
    sintetizador(f"Tu tiempo es:{cronos}")


@bot.command()
async def tema(ctx):
    idea = topic()
    await ctx.send(f"Tu tema es:{idea}")
    sintetizador(f"Tu tema es:{idea}")
    images = os.listdir(f'./Image/Temas/{idea}')
    for img_name in images:
        with open(f'./Image/Temas/{idea}/{img_name}', 'rb') as f:
            print(f'./Image/Temas/{idea}/{img_name}')
            picture = discord.File(f)
            await ctx.send(file=picture)


@bot.command()
async def gama(ctx):
    tonos = shades()
    await ctx.send(f"Tu gama de tonos es:{tonos}")
    sintetizador(f"Tu gama de tonos es:{tonos}")
    images = os.listdir(f'./Image/Gamas/{tonos}')
    for img_name in images:
        with open(f'./Image/Gamas/{tonos}/{img_name}', 'rb') as f:
            print(f'./Image/Gamas/{tonos}/{img_name}')
            picture = discord.File(f)
            await ctx.send(file=picture)


@bot.command()
async def arte(ctx):
    forma = tool()
    await ctx.send(f"Lo tienes que hacer de forma:{forma}")
    sintetizador(f"Lo tienes que hacer de forma:{forma}")


@bot.command()
async def estilo(ctx):
    tipo = style()
    artista = artistas(tipo)
    text = f"Tu estilo va a ser:{tipo}, artista representativo: {artista}"
    await ctx.send(text)
    foto = (f"./Image/artistas/{artista}.jpg")
    await ctx.send(file=discord.File(foto))
    sintetizador(text)
    images = os.listdir(f'./Image/Estilos/{tipo}')
    for img_name in images:
        with open(f'./Image/Estilos/{tipo}/{img_name}', 'rb') as f:
            print(f'./Image/Estilos/{tipo}/{img_name}')
            picture = discord.File(f)
            await ctx.send(file=picture)

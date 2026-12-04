
import asyncio

import discord
from discord.ext import commands
import random

from settings import settings
from bot_logic import gen_emodji, flip_coin, gen_pass, chatbot


# CONFIGURACOES

intents = discord.Intents.default()

intents.members = True
intents.message_content = True

bot = commands.Bot(
    command_prefix="$",
    description="Klaudi - Bot multifuncional",
    intents=intents,
    help_command=None
)


@bot.event
async def on_voice_state_update(member, before, after):

    if member.id == bot.user.id:
        return

    print("USUÁRIO:", member.name)

    if before.channel is None and after.channel is not None:
        print("ENTROU NO CANAL:", after.channel.name)

    elif before.channel is not None and after.channel is None:
        print("SAIU DO CANAL")

    elif before.channel != after.channel:
        print("TROCOU DE CANAL")



# EVENTO DE INICIALIZACAO
@bot.event
async def on_ready():
    print("=" * 40)
    print(f"Bot conectado: {bot.user}")
    print(f"ID: {bot.user.id}")
    print("Todos os sistemas funcionando!")
    print("=" * 40)


# COMANDOS BASICOS
@bot.command()
async def hello(ctx):
    await ctx.send(f"Olá, {ctx.author.mention}! ")


@bot.command()
async def bye(ctx):
    await ctx.send("Até mais! ")


@bot.command()
async def smile(ctx):
    await ctx.send(gen_emodji())


@bot.command()
async def coin(ctx):
    await ctx.send(flip_coin())


# GERADOR DE SENHAS
@bot.command(name="senha", aliases=["pass"])
async def generate_pass(ctx, tamanho: int = 16):

    senha = gen_pass(tamanho)

    if senha is None:
        await ctx.send("Escolha entre 8 e 64 caracteres!")
        return

    try:
        await ctx.author.send(
            f" **Sua senha foi gerada!**\n`{senha}`"
        )
        await ctx.send("Senha enviada na sua mensagem privada!")

    except discord.Forbidden:
        await ctx.send("Não consegui enviar mensagem privada.")


# CHATBOT
@bot.command()
async def chat(ctx, *, texto=None):

    if not texto:
        await ctx.send("Exemplo: `$chat oi`")
        return

    await ctx.send(chatbot(texto))


# SOMA
@bot.command()
async def add(ctx, left: int, right: int):
    await ctx.send(f" Resultado: **{left + right}**")


# ROLETA DE DADOS
@bot.command()
async def roll(ctx, dice: str):

    try:
        rolls, limit = map(int, dice.lower().split("d"))

        if not 1 <= rolls <= 20 or not 2 <= limit <= 1000:
            await ctx.send("Use até 20 dados e lados entre 2 e 1000.")
            return

    except ValueError:
        await ctx.send("Formato inválido! Exemplo: `$roll 2d6`")
        return

    results = [
        random.randint(1, limit)
        for _ in range(rolls)
    ]

    await ctx.send(
        f"🎲 Resultados: {results}\n"
        f"Total: **{sum(results)}**"
    )


# ESCOLHER OPCOES
@bot.command()
async def choose(ctx, *choices: str):

    if len(choices) < 2:
        await ctx.send("Informe pelo menos duas opções!")
        return

    choice = random.choice(choices)

    await ctx.send(f" Minha escolha: **{choice}**")


# REPETIR MENSAGEM
@bot.command()
async def repeat(ctx, times: int, *, content="Repetindo..."):

    if not 1 <= times <= 10:
        await ctx.send("Escolha entre 1 e 10 repetições.")
        return

    for i in range(times):
        await ctx.send(content)


# DATA DE ENTRADA DE UM MEMBRO
@bot.command()
async def joined(ctx, member: discord.Member):

    if member.joined_at is None:
        await ctx.send("Não consegui encontrar a data de entrada.")
        return

    date = discord.utils.format_dt(member.joined_at, style="F")

    await ctx.send(
        f" **{member.display_name}** entrou no servidor em {date}."
    )


# GRUPO COOL
@bot.group(invoke_without_command=True)
async def cool(ctx, *, name=None):

    if name is None:
        await ctx.send("Experimente `$cool bot`!")
    else:
        await ctx.send(f"Não, {name} não é legal ")


@cool.command(name="bot")
async def cool_bot(ctx):
    await ctx.send("Sim! O Klaudi é muito legal! ")


# AJUDA PERSONALIZADA
@bot.command(name="help")
async def help_command(ctx):

    await ctx.send(
        "** KLAUDI - LISTA DE COMANDOS**\n\n"

        "** Básicos**\n"
        "`$hello` - Cumprimento\n"
        "`$bye` - Despedida\n"
        "`$smile` - Emoji aleatório\n"
        "`$coin` - Cara ou coroa\n\n"

        "** Utilidades**\n"
        "`$senha 16` - Gerar senha\n"
        "`$chat oi` - Conversar com o bot\n"
        "`$add 10 5` - Somar números\n"
        "`$roll 2d6` - Rolar dados\n"
        "`$choose pizza hambúrguer` - Escolher opção\n"
        "`$repeat 3 Olá` - Repetir mensagem\n\n"

        "**👥 Servidor**\n"
        "`$joined @usuário` - Data de entrada\n"
        "`$cool bot` - Verificar se o bot é legal\n\n"

        "`$help` - Mostrar esta lista"
    )


# TRATAMENTO DE ERROS
@bot.event
async def on_command_error(ctx, error):

    if isinstance(error, commands.CommandNotFound):
        await ctx.send(" Comando não encontrado! Use `$help`.")

    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(" Faltou um argumento! Confira `$help`.")

    elif isinstance(error, commands.BadArgument):
        await ctx.send(" Argumento inválido! Confira o comando.")

    elif isinstance(error, commands.TooManyArguments):
        await ctx.send(" Você colocou argumentos demais!")

    else:
        print(f"Erro: {error}")


# INICIAR BOT
TOKEN = settings["TOKEN"]

if not TOKEN or TOKEN == "SEU_NOVO_TOKEN_AQUI":
    raise RuntimeError("Configure seu token no settings.py!")

async def main():
    async with bot:
    
        await bot.start(TOKEN)


asyncio.run(main())

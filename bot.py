```python
import os
import time
from collections import defaultdict
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

user_messages = defaultdict(list)
SPAM_LIMIT = 5
TIME_WINDOW = 7


@bot.event
async def on_ready():
    print(f"[ONLINE] Sistema de seguridad activo como {bot.user}")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="la seguridad del servidor",
        )
    )


@bot.event
async def on_message(message):
    if message.author.bot or not message.guild:
        return

    now = time.time()
    user_id = message.author.id
    user_messages[user_id] = [t for t in user_messages[user_id] if now - t < TIME_WINDOW]
    user_messages[user_id].append(now)

    if len(user_messages[user_id]) > SPAM_LIMIT:
        try:
            await message.delete()
            until = discord.utils.utcnow() + discord.timedelta(minutes=5)
            await message.author.timeout(until, reason="AutoMod: Flood/Spam detectado")
            await message.channel.send(
                f"🛡️ {message.author.mention} ha sido silenciado 5 minutos por spam.",
                delete_after=6,
            )
            user_messages[user_id].clear()
        except discord.Forbidden:
            pass

    await bot.process_commands(message)


@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int = 10):
    """Limpia una cantidad específica de mensajes en el canal."""
    deleted = await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"🧹 Se eliminaron **{len(deleted) - 1}** mensajes.", delete_after=4)


@bot.command()
@commands.has_permissions(administrator=True)
async def lockdown(ctx):
    """Bloquea el canal actual para el rol @everyone."""
    overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
    overwrite.send_messages = False
    await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    await ctx.send("🔒 **Canal bloqueado.** Solo el staff puede escribir aquí.")


if __name__ == "__main__":
    token = os.getenv("DISCORD_TOKEN", "PON_TU_TOKEN_AQUI")
    bot.run(token)

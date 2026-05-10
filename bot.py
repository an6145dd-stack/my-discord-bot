import discord
from discord.ext import commands
import os

# 봇 기본 설정
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'봇 로그인 성공: {bot.user.name}')

# !컴퓨터 명령어
@bot.command(name="컴퓨터")
async def pc(ctx):
    embed = discord.Embed(title="💻 PC 실행기 현황", color=0x3498db)
    embed.add_field(name="Windows", value="• Solara: 🟢\n• Xeno: 🟢\n• Wave: 🟡", inline=False)
    embed.add_field(name="Mac", value="• MacSploit: 🟢", inline=False)
    embed.set_footer(text="데이터 출처: weao.xyz")
    await ctx.send(embed=embed)

# !핸드폰 명령어
@bot.command(name="핸드폰")
async def mobile(ctx):
    embed = discord.Embed(title="📱 모바일 실행기 현황", color=0xe74c3c)
    embed.add_field(name="Android", value="• Delta: 🟢\n• Codex: 🟢\n• Arceus X: 🟢", inline=False)
    embed.add_field(name="iOS", value="• Delta: 🟢\n• AppleWare: 🔴", inline=False)
    embed.set_footer(text="데이터 출처: weao.xyz")
    await ctx.send(embed=embed)

# 토큰은 보안을 위해 Railway 환경변수에서 가져옵니다.
bot.run(os.getenv("TOKEN"))

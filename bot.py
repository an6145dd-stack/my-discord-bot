import discord
from discord.ext import commands
import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# 사이트에서 실시간으로 상태를 훑어오는 함수
def get_live_status():
    url = "https://weao.xyz"
    headers = {'User-Agent': 'Mozilla/5.0'} # 사람인 척 하기
    try:
        response = requests.get(url, headers=headers, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')
        text = soup.get_text()
        
        # 특정 단어를 찾아서 이모지 결정
        def check(name):
            if name in text:
                # 해당 이름 근처 100글자 내에 Updated가 있는지 확인
                idx = text.find(name)
                section = text[idx:idx+100]
                return "🟢" if "Updated" in section else "🔴"
            return "⚪"

        return {
            "Solara": check("Solara"), "Xeno": check("Xeno"), "Wave": check("Wave"),
            "Delta": check("Delta"), "Codex": check("Codex"), "Hydrogen": check("Hydrogen")
        }
    except:
        return None

@bot.command(name="컴퓨터")
async def pc(ctx):
    msg = await ctx.send("🔍 weao.xyz에서 실시간 상태를 가져오는 중...")
    status = get_live_status()
    await msg.delete() # 로딩 메시지 삭제

    embed = discord.Embed(title="💻 Windows 실시간 현황", color=0x3498db)
    if status:
        val = f"• **Solara**: {status['Solara']}\n• **Xeno**: {status['Xeno']}\n• **Wave**: {status['Wave']}"
    else:
        val = "⚠️ 사이트 연결 실패"
    
    embed.add_field(name="상태판", value=val, inline=False)
    embed.set_footer(text=f"정보 출처: weao.xyz • {datetime.now().strftime('%H:%M')}")
    await ctx.send(embed=embed)

@bot.command(name="핸드폰")
async def mobile(ctx):
    msg = await ctx.send("🔍 실시간 확인 중...")
    status = get_live_status()
    await msg.delete()

    embed = discord.Embed(title="📱 Mobile 실시간 현황", color=0x2ecc71)
    if status:
        val = f"• **Delta**: {status['Delta']}\n• **Codex**: {status['Codex']}\n• **Hydrogen**: {status['Hydrogen']}"
    else:
        val = "⚠️ 사이트 연결 실패"
    
    embed.add_field(name="상태판", value=val, inline=False)
    embed.set_footer(text=f"정보 출처: weao.xyz • {datetime.now().strftime('%H:%M')}")
    await ctx.send(embed=embed)

bot.run(os.getenv("TOKEN"))

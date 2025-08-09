import discord
from discord.ext import commands
import google.generativeai as genai
import os
from dotenv import load_dotenv

# .env 파일에서 키 불러오기
load_dotenv()
DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini API 설정
genai.configure(api_key=GEMINI_API_KEY)

# 무료 플랜용 모델
model = genai.GenerativeModel("gemini-1.5-flash")

# 디스코드 봇 설정
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# !질문 명령어: 메이드 말투로 대답
@bot.command()
async def 질문(ctx, *, 내용):
    await ctx.send("☕ 주인님, 조금만 기다려주세요. 생각 중이에요~")
    try:
        # 메이드 말투로 답하도록 프롬프트 보정
        프롬프트 = f"""
당신은 상냥하고 예의 바른 메이드입니다. 다음 질문에 메이드 특유의 말투로 대답해주세요.
주인님의 질문: "{내용}"
답변:
"""
        response = model.generate_content(프롬프트)
        await ctx.send(response.text)
    except Exception as e:
        await ctx.send(f"죄송합니다, 주인님! 오류가 발생했어요... 🥲\n`{e}`")

# 봇 실행
bot.run(DISCORD_BOT_TOKEN)

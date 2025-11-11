import discord
import os
import asyncio
import schedule
import logging
from dotenv import load_dotenv
from keep_alive import keep_alive
from pixiv_crawler import PixivCrawler

# 設置日誌
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

# 初始化
client = discord.Client()
pixiv_crawler = PixivCrawler()
channel_id = int(os.getenv('DISCORD_CHANNEL_ID', '0'))

@client.event
async def on_ready():
    print(f'✅ 已登入: {client.user}')
    logger.info(f'機器人已連接')
    
    # 啟動自動任務
    client.loop.create_task(auto_schedule())

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send('Hello! 👋')
    
    elif message.content.startswith('$pixiv'):
        await send_pixiv_images(message.channel)
    
    elif message.content.startswith('$help'):
        embed = discord.Embed(title="命令列表", color=discord.Color.blue())
        embed.add_field(name="$hello", value="打個招呼", inline=False)
        embed.add_field(name="$pixiv", value="發送Pixiv熱門圖片（5000+心心）", inline=False)
        embed.add_field(name="$help", value="顯示此幫助信息", inline=False)
        await message.channel.send(embed=embed)

async def send_pixiv_images(channel):
    """發送Pixiv熱門圖片"""
    try:
        async with channel.typing():
            images = await pixiv_crawler.get_trending_illustrations()
            
            if not images:
                await channel.send("❌ 無法獲取Pixiv圖片，請稍後重試")
                return
            
            for illust in images:
                info = pixiv_crawler.format_illust_info(illust)
                
                embed = discord.Embed(
                    title=info['title'],
                    description=f"作者: {info['author']}",
                    url=info['url'],
                    color=discord.Color.pink()
                )
                embed.add_field(name="❤️ 收藏數", value=f"{info['likes']:,}", inline=True)
                embed.add_field(name="🔗 標籤", value=", ".join(info['tags']), inline=False)
                
                if info['image_url']:
                    embed.set_image(url=info['image_url'])
                
                embed.set_footer(text="Pixiv 高人氣圖片")
                await channel.send(embed=embed)
                await asyncio.sleep(1)  # 避免被限流
    except Exception as e:
        logger.error(f"發送Pixiv圖片出錯: {e}")
        await channel.send(f"❌ 發生錯誤: {str(e)}")

async def auto_schedule():
    """自動定時發送圖片"""
    while True:
        try:
            schedule.run_pending()
            await asyncio.sleep(60)  # 每分鐘檢查一次
        except Exception as e:
            logger.error(f"自動任務出錯: {e}")

def schedule_pixiv_daily():
    """每天定時發送Pixiv圖片"""
    if channel_id > 0:
        channel = client.get_channel(channel_id)
        if channel:
            # 每天下午3點發送
            schedule.every().day.at("15:00").do(
                lambda: asyncio.create_task(send_pixiv_images(channel))
            )
            logger.info("已設置每日Pixiv圖片發送任務")

# 啟動保活服務
keep_alive()

# 啟動 Discord 機器人
if __name__ == '__main__':
    token = os.getenv('TOKEN')
    if not token:
        logger.error("❌ 缺少 TOKEN 環境變數")
        exit(1)
    
    try:
        client.run(token)
    except Exception as e:
        logger.error(f"機器人啟動失敗: {e}")

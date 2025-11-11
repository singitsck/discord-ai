import os
import aiohttp
import asyncio
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class PixivCrawler:
    """Pixiv 圖片爬蟲 - 獲取高人氣圖片"""
    
    def __init__(self):
        self.base_url = "https://api.pixiv.net/v1"
        self.access_token = None
        self.refresh_token = os.getenv('PIXIV_REFRESH_TOKEN')
        self.min_likes = 5000
        
    async def refresh_access_token(self):
        """更新 access token"""
        if not self.refresh_token:
            logger.error("PIXIV_REFRESH_TOKEN 未設置")
            return False
            
        try:
            async with aiohttp.ClientSession() as session:
                data = {
                    'client_id': 'MOBrBDS8blbauoSck0ZfDbtQz0dEK3Wn5jomzkt6qQ',
                    'client_secret': 'lsACUpVIJ2nDEsF3GcJx8KYiDXV8FRRFutGnpeEWlls',
                    'grant_type': 'refresh_token',
                    'refresh_token': self.refresh_token
                }
                async with session.post(
                    'https://oauth.secure.pixiv.net/auth/token',
                    data=data
                ) as resp:
                    if resp.status == 200:
                        result = await resp.json()
                        self.access_token = result['access_token']
                        self.refresh_token = result['refresh_token']
                        logger.info("Pixiv token 更新成功")
                        return True
                    else:
                        logger.error(f"Token 更新失敗: {resp.status}")
                        return False
        except Exception as e:
            logger.error(f"更新 Pixiv token 出錯: {e}")
            return False
    
    async def get_trending_illustrations(self):
        """獲取趨勢插圖（超過5000心心的）"""
        if not self.access_token:
            if not await self.refresh_access_token():
                return []
        
        try:
            headers = {
                'Authorization': f'Bearer {self.access_token}',
                'User-Agent': 'PixivIOSApp/7.13.3'
            }
            
            async with aiohttp.ClientSession() as session:
                # 獲取趨勢插圖
                params = {
                    'filter': 'for_ios',
                    'include_ranking_illusts': True
                }
                async with session.get(
                    f'{self.base_url}/illust/ranking',
                    headers=headers,
                    params=params
                ) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        illusts = data.get('illusts', [])
                        
                        # 篩選超過5000心心的
                        popular = [
                            illust for illust in illusts
                            if illust.get('total_bookmarks', 0) >= self.min_likes
                        ]
                        
                        logger.info(f"找到 {len(popular)} 張超過5000心心的圖片")
                        return popular[:5]  # 返回前5張
                    else:
                        logger.error(f"API 請求失敗: {resp.status}")
                        return []
        except Exception as e:
            logger.error(f"獲取 Pixiv 圖片出錯: {e}")
            return []
    
    def format_illust_info(self, illust):
        """格式化插圖信息"""
        return {
            'id': illust.get('id'),
            'title': illust.get('title'),
            'author': illust.get('user', {}).get('name'),
            'likes': illust.get('total_bookmarks', 0),
            'url': f"https://www.pixiv.net/artworks/{illust.get('id')}",
            'image_url': illust.get('image_urls', {}).get('medium'),
            'tags': [tag.get('name') for tag in illust.get('tags', [])[:5]]
        }

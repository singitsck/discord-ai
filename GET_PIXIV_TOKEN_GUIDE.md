# 📸 獲取 Pixiv Refresh Token 指南

## 什麼是 Refresh Token？

Pixiv Refresh Token 是用於長期授權訪問 Pixiv API 的令牌。它允許機器人在不需要每次都重新登錄的情況下获取圖片。

## ⚙️ 方法 1：使用 pixiv-auth 工具（推薦）

這是最簡單和最安全的方法。

### 步驟 1：安裝 pixiv-auth

```bash
pip install pixiv-auth
```

### 步驟 2：獲取 Token

```bash
python -c "
from pixiv_auth import PixivAuth
auth = PixivAuth()
token = auth.login('your_pixiv_username', 'your_pixiv_password')
print(f'Refresh Token: {token}')
"
```

或者創建一個腳本：

```bash
cat > get_pixiv_token.py << 'EOF'
from pixiv_auth import PixivAuth

username = input('輸入 Pixiv 用戶名: ')
password = input('輸入 Pixiv 密碼: ')

try:
    auth = PixivAuth()
    token = auth.login(username, password)
    print(f'\n✅ 成功獲取 Token！')
    print(f'Refresh Token: {token}')
    print(f'\n將此 Token 添加到 .env 文件：')
    print(f'PIXIV_REFRESH_TOKEN={token}')
except Exception as e:
    print(f'❌ 錯誤: {e}')
EOF

python get_pixiv_token.py
```

## 🔍 方法 2：使用瀏覽器開發工具手動提取

### 步驟 1：打開開發工具

1. 訪問 [https://accounts.pixiv.net/login](https://accounts.pixiv.net/login)
2. 按 **F12** 打開瀏覽器開發工具
3. 進入 **Network** 標籤

### 步驟 2：登錄 Pixiv

1. 輸入你的 Pixiv 用戶名和密碼
2. 點擊登錄

### 步驟 3：查找 Refresh Token

1. 在 Network 標籤中查找名為 `auth/token` 的請求
2. 點擊該請求
3. 進入 **Response** 標籤
4. 找到 `refresh_token` 字段
5. 複製整個 token 值（不包括引號）

### 步驟 4：保存 Token

```bash
# 編輯 .env 文件
nano .env

# 或使用其他編輯器
vim .env
```

粘貼：
```env
PIXIV_REFRESH_TOKEN=your_copied_token_here
```

## 🐍 方法 3：使用 pixivpy3（用於開發）

如果你想要更多控制，可以使用 `pixivpy3` 庫：

```bash
pip install pixivpy3
```

創建獲取 token 的腳本：

```python
from pixivpy3 import AppPixivAPI

api = AppPixivAPI()

# 登錄
try:
    # 方法 A：使用用戶名和密碼
    api.auth(username='your_username', password='your_password')
    
    # 獲取 refresh_token
    print(f"Refresh Token: {api.access_token}")
    
except Exception as e:
    print(f"登錄失敗: {e}")
    print("提示: 檢查用戶名和密碼是否正確")
```

## 🔑 驗證 Token 是否有效

運行以下命令測試 token：

```bash
python << 'EOF'
import asyncio
from src.pixiv_crawler import PixivCrawler

async def test_token():
    crawler = PixivCrawler()
    # 設置 token
    crawler.refresh_token = "your_token_here"
    
    # 嘗試刷新 token
    success = await crawler.refresh_access_token()
    
    if success:
        print("✅ Token 有效！")
    else:
        print("❌ Token 無效或已過期")

asyncio.run(test_token())
EOF
```

## ⚠️ 安全建議

1. **保密 Token** - 不要在公開的地方分享你的 token
2. **定期更新** - 建議每 3-6 個月更新一次 token
3. **使用環境變數** - 不要在代碼中硬編碼 token
4. **不要提交到 Git** - 確保 `.env` 在 `.gitignore` 中

## 🐛 常見問題

### Q：Token 過期了怎麼辦？

**A：** 重新運行上述步驟之一，獲取新的 token。舊 token 會自動失效。

### Q：登錄失敗："Invalid username or password"

**A：** 檢查以下項目：
1. 用戶名和密碼是否正確
2. 賬戶是否被鎖定
3. 是否啟用了雙因素認證（如有，需要特殊處理）

### Q：獲取圖片時顯示 "Unauthorized"

**A：** 這表示 token 已過期。重新生成一個新的 token。

### Q：如何撤銷 Token 權限？

**A：** 在 Pixiv 官方網站上：
1. 進入[賬戶設置](https://www.pixiv.net/user/settings)
2. 進入 **アプリ連携** (應用連接)
3. 找到已授權的應用
4. 點擊 **削除** (刪除) 撤銷權限

## 🔄 Token 刷新原理

我們的機器人會自動使用 refresh token 獲取新的 access token：

```python
# 自動流程
1. 使用 PIXIV_REFRESH_TOKEN 進行身份驗證
2. 獲取新的 access_token（短期，幾小時有效）
3. 使用 access_token 調用 API
4. 當 access_token 過期時，重複步驟 1-2
```

這樣你不需要手動管理 token，機器人會自動保持連接。

## 📚 相關資源

- [Pixiv Developer API](https://www.pixiv.net/mypixiv)
- [pixivpy3 GitHub](https://github.com/upbit/pixiv_api)
- [pixiv-auth GitHub](https://github.com/upbit/pixiv_api_auth)

## ✅ 檢查清單

- [ ] 選擇獲取方法
- [ ] 成功獲取 refresh token
- [ ] 將 token 保存到 `.env` 文件
- [ ] 驗證 token 有效性
- [ ] 確保 `.env` 在 `.gitignore` 中
- [ ] 測試機器人是否能獲取圖片

## 🚀 下一步

完成 token 配置後，進行以下操作：

1. 編輯 `.env` 文件：
   ```bash
   nano .env
   ```

2. 填入所有必需的環境變數：
   ```env
   TOKEN=your_discord_token
   DISCORD_CHANNEL_ID=your_channel_id
   PIXIV_REFRESH_TOKEN=your_pixiv_token
   ```

3. 啟動機器人：
   ```bash
   docker-compose up -d
   docker-compose logs -f
   ```

4. 在 Discord 中測試命令：
   ```
   $pixiv    - 發送 Pixiv 高人氣圖片
   $help     - 顯示幫助
   ```

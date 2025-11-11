# 🤖 獲取 Discord Bot Token 指南

## 📝 步驟 1：進入 Discord Developer Portal

1. 訪問 [Discord Developer Portal](https://discord.com/developers/applications)
2. 用你的 Discord 賬戶登錄（如果還沒有，先註冊一個）

## 🆕 步驟 2：創建新應用

1. 點擊右上角的 **"New Application"** 按鈕
2. 輸入應用名稱（例如：`discord-ai` 或 `Pixiv Bot`）
3. 接受服務條款並點擊 **"Create"**

![Create Application](https://cdn.discordapp.com/attachments/...)

## 🔑 步驟 3：獲取 Token

### 方法 A：從 General 標籤（推薦）

1. 在左側菜單選擇 **"General Information"**
2. 你會看到 **"Application ID"** 和 **"Public Key"**（記下這些，稍後可能需要）
3. 點擊左側菜單的 **"Bot"** 選項

### 方法 B：直接進入 Bot 設置

1. 在左側菜單點擊 **"Bot"**
2. 如果還沒有 Bot，點擊 **"Add Bot"** 按鈕
3. 在 "TOKEN" 部分，點擊 **"Copy"** 按鈕複製 Token

⚠️ **重要：** Token 就像密碼一樣重要。不要將其分享給任何人！

## 🔐 步驟 4：配置 Bot 權限

在 "Bot" 頁面中，向下滾動找到 **"SCOPES"** 和 **"PERMISSIONS"** 部分：

### SCOPES（作用域）
勾選以下選項：
- ✅ `bot` - 讓應用作為 Bot 運行
- ✅ `applications.commands` - 斜杠命令

### PERMISSIONS（權限）
勾選以下權限：
- ✅ Send Messages - 發送消息
- ✅ Send Messages in Threads - 在主題中發送消息
- ✅ Embed Links - 嵌入鏈接
- ✅ Attach Files - 附加文件
- ✅ Read Message History - 讀取消息歷史
- ✅ Add Reactions - 添加表情反應

**生成邀請 URL：**
1. 複製下方生成的 URL（在 SCOPES 下方）
2. 在瀏覽器中打開該 URL
3. 選擇要添加 Bot 的服務器
4. 確認權限

## 📦 步驟 5：保存 Token

1. 複製你的 Bot Token（在 "Bot" → "TOKEN" 部分點擊 Copy）
2. 將其粘貼到 `.env` 文件中：

```bash
# 編輯 .env 文件
nano .env
```

填入：
```env
TOKEN=your_bot_token_here  # 粘貼你複製的 Token
DISCORD_CHANNEL_ID=0
PIXIV_REFRESH_TOKEN=your_pixiv_refresh_token_here
```

3. 保存文件（按 Ctrl+X, 然後 Y, 再 Enter）

## 🔄 步驟 6：重新生成 Token（如果洩露）

1. 進入 [Discord Developer Portal](https://discord.com/developers/applications)
2. 選擇你的應用
3. 進入 "Bot" 標籤
4. 在 TOKEN 部分，點擊 **"Regenerate"** 按鈕
5. 確認重新生成
6. 使用新的 Token

⚠️ **警告：** 舊 Token 會立即失效！

## 🧪 步驟 7：測試 Token

運行機器人，查看是否能成功連接：

```bash
# 使用 Docker 運行
docker-compose up -d
docker-compose logs -f

# 或直接運行 Python
python src/main.py
```

你應該會看到類似的日誌：
```
✅ 已登入: YourBotName#1234
機器人已連接
```

## 💡 常見問題

### Q：Token 是什麼樣的？

**A：** Token 看起來像一串很長的字符，格式類似：
```
YOUR_DISCORD_BOT_TOKEN_HERE
(包含字母、數字和特殊字符)
```

**重要：** 不要分享你的實際 Token！


### Q：在哪裡可以找到 Bot 的邀請鏈接？

**A：** 有兩種方法：

**方法 1：通過 Developer Portal**
1. 進入應用設置
2. 進入 "Bot" 標籤
3. 向下滾動到 "SCOPES" 部分
4. 選擇 `bot` 和其他需要的 scopes
5. 複製生成的 URL

**方法 2：手動構建**
```
https://discord.com/api/oauth2/authorize?client_id=YOUR_CLIENT_ID&permissions=PERMISSIONS_NUMBER&scope=bot%20applications.commands
```

### Q：Bot 無法發送消息怎麼辦？

**A：** 檢查以下項目：
1. Bot 是否在服務器中（通過邀請鏈接添加）
2. Bot 是否有發送消息的權限
3. Bot 是否被禁言或禁用
4. 檢查機器人日誌中的錯誤信息

### Q：如何刪除 Bot？

**A：** 在 [Discord Developer Portal](https://discord.com/developers/applications) 中：
1. 選擇應用
2. 滾動到底部
3. 點擊 **"Delete Application"**

## 🔒 安全建議

1. **絕不要分享 Token** - 任何人有 Token 就能控制你的 Bot
2. **定期重新生成** - 如果懷疑洩露，立即重新生成
3. **使用環境變數** - 不要在代碼中硬編碼 Token
4. **限制 Bot 權限** - 只給予必要的權限
5. **監控 Bot 活動** - 定期檢查 Bot 的操作日誌

## 📚 相關資源

- [Discord Developer Portal](https://discord.com/developers/applications)
- [Discord.py 文檔](https://discordpy.readthedocs.io/)
- [Discord API 文檔](https://discord.com/developers/docs)

## ✅ 檢查清單

- [ ] 創建了 Discord 應用
- [ ] 添加了 Bot
- [ ] 複製了 Token
- [ ] 將 Token 保存到 `.env` 文件
- [ ] 配置了 Bot 權限
- [ ] 將 Bot 添加到服務器
- [ ] 測試了 Bot 連接
- [ ] Token 安全保存（不要分享）

# 🚀 Replit 部署指南

Replit 是部署 Discord Bot 最簡單的方式。無需配置服務器，自動保活，完全免費！

## ⚡ 5 分鐘快速開始

### 1️⃣ 進入 Replit

1. 訪問 [https://replit.com](https://replit.com)
2. 用 GitHub 賬戶登錄（推薦）或創建新賬戶

### 2️⃣ 創建新 Repl

1. 點擊 **"+ Create"** 按鈕
2. 選擇 **"Python"**
3. 命名為 `discord-ai`
4. 點擊 **"Create Repl"**

### 3️⃣ 導入代碼

在 Repl 中運行以下命令：

```bash
git clone https://github.com/singitsck/discord-ai.git .
```

或者連接 GitHub 倉庫：
1. 點擊 **"Tools"** → **"Version control"**
2. 選擇 **"Connect to GitHub"**
3. 選擇 `discord-ai` 倉庫

### 4️⃣ 安裝依賴

在終端運行：
```bash
pip install -r requirements.txt
```

### 5️⃣ 設置環境變數

1. 點擊左側的 **"Secrets"** 🔒 按鈕
2. 添加以下 Secrets：
   ```
   TOKEN=your_discord_bot_token
   DISCORD_CHANNEL_ID=your_channel_id
   PIXIV_REFRESH_TOKEN=your_pixiv_token
   ```

### 6️⃣ 運行 Bot

1. 點擊 **"Run"** 按鈕
2. 看到 `✅ 已登入: YourBotName#1234` 表示成功！

### ✅ 完成！

你的 Bot 現在運行在 Replit 上，即使關閉網頁也會繼續運行。

---

## 🔄 更新代碼

### 方法 1：從 GitHub 拉取（推薦）

如果你已連接 GitHub，點擊 **"Tools"** → **"Git"** → **"Pull"**

### 方法 2：手動更新

```bash
git pull origin main
pip install -r requirements.txt
# 按 Ctrl+C 停止 Bot，然後重新點擊 Run
```

---

## 🔐 環境變數

### 在 Replit 中設置 Secrets

**為什麼使用 Secrets？**
- 🔒 保護敏感信息
- 🔄 代碼更新時不會丟失
- 👥 可以安全分享代碼

**步驟：**
1. 點擊左側的 **"Secrets"** 🔒 按鈕
2. 點擊 **"Add new secret"**
3. 填入 `KEY` 和 `VALUE`
4. 點擊 **"Add Secret"**

**需要設置的 Secrets：**

| KEY | VALUE | 獲取方法 |
|-----|-------|---------|
| `TOKEN` | Discord Bot Token | [GET_TOKEN_GUIDE.md](../GET_TOKEN_GUIDE.md) |
| `DISCORD_CHANNEL_ID` | 頻道 ID | 右鍵頻道 → 複製 ID |
| `PIXIV_REFRESH_TOKEN` | Pixiv Token | [GET_PIXIV_TOKEN_GUIDE.md](../GET_PIXIV_TOKEN_GUIDE.md) |

---

## 📊 監控和調試

### 查看日誌

Bot 運行時的所有輸出都會顯示在 Replit 的終端中。

```
✅ 已登入: YourBotName#1234
機器人已連接
[INFO] 機器人已連接
```

### 遇到錯誤？

**常見錯誤：**

1. **`ModuleNotFoundError: No module named 'discord'`**
   - 運行：`pip install -r requirements.txt`

2. **`Forbidden`（禁止訪問）**
   - Token 可能過期或無效
   - 重新生成 Token 並更新 Secret

3. **`Bot is not responding`**
   - 檢查網絡連接
   - 重啟 Bot（按 Ctrl+C，然後點擊 Run）

---

## 🎮 在 Discord 測試

1. 在你的 Discord 服務器中找到 Bot
2. 輸入命令：
   ```
   $help        - 顯示幫助
   $hello       - 打個招呼
   $pixiv       - 發送 Pixiv 圖片
   ```

---

## ⏰ 保活機制

**Replit 的自動保活服務：**

✅ **免費用戶也能保活！**

我們的 `keep_alive.py` 會啟動一個 Flask 服務器，Replit 會自動 ping 它來保持應用運行。

```python
# keep_alive.py - 自動運行
@app.route('/')
def home():
    return "Hello. I am alive!"
```

这意味著你的 Bot 可以 **24/7 運行**，即使你不在線！

---

## 💰 費用

| 功能 | 免費 | 付費 |
|------|------|------|
| 運行時間 | ⏰ 有限 | ♾️ 無限 |
| 保活 | ✅ 支持 | ✅ 支持 |
| 計算資源 | 標準 | 更多 |
| **最適合** | 學習/小型 Bot | 生產環境 |

**建議：** 免費版本對 Discord Bot 足夠。如果需要更多計算資源，升級到 Replit Pro（$7/月）。

---

## 🔄 後續更新

### 推送代碼自動更新

如果你連接了 GitHub：

1. 在本地編輯代碼
2. `git push` 到 GitHub
3. 在 Replit 中點擊 **"Tools"** → **"Git"** → **"Pull"**
4. 重啟 Bot

或者使用 GitHub Actions 自動拉取（高級用法）。

---

## 🆘 常見問題

### Q: Bot 突然停止運行怎麼辦？

**A:** 
1. 檢查終端是否顯示錯誤
2. 點擊 **"Run"** 重新啟動
3. 檢查 Secrets 是否過期

### Q: 怎樣讓 Bot 在後台運行？

**A:** Replit 會自動保持 Bot 運行。只要不關閉 Repl，Bot 就會一直運行。

### Q: 我想在多台設備上運行怎麼辦？

**A:** 
1. 一個 Repl 實例 = 一個 Bot
2. 如果想在多個地方運行同一個 Bot，只保留一個 Repl 運行
3. 或者創建多個 Discord Bot 應用

### Q: 怎樣升級到付費版本？

**A:** 
1. 點擊左上角你的頭像
2. 進入 **"Account"** → **"Billing"**
3. 選擇 **"Replit Pro"**

### Q: 有沒有 Replit 的 Discord 服務器？

**A:** 有的！[Replit Discord 社群](https://discord.gg/replit)

---

## 📈 下一步

### 基本使用後：
1. ✅ 在 Discord 中測試所有命令
2. ✅ 查看日誌確保一切正常
3. ✅ 邀請朋友加入 Discord 服務器

### 進階功能：
1. 🔧 修改 `src/main.py` 添加新命令
2. 📊 集成數據庫
3. 🤖 添加更多自動化功能

---

## 🔗 相關資源

- [Replit 官方文檔](https://docs.replit.com/)
- [Replit Python 指南](https://docs.replit.com/tutorials/python/intro-to-python)
- [Discord.py 文檔](https://discordpy.readthedocs.io/)
- [Discord Developer Portal](https://discord.com/developers/applications)

---

## ✅ 檢查清單

完成以下步驟表示成功設置：

- [ ] 在 Replit 創建了 Repl
- [ ] 導入了代碼
- [ ] 安裝了依賴
- [ ] 設置了所有 Secrets
- [ ] Bot 成功登入
- [ ] 測試了 `$help` 命令
- [ ] 在 Discord 中看到 Bot 回應

---

**祝你使用愉快！🎉**

遇到問題？查看 [../../GET_TOKEN_GUIDE.md](../GET_TOKEN_GUIDE.md) 或 [../../GET_PIXIV_TOKEN_GUIDE.md](../GET_PIXIV_TOKEN_GUIDE.md)。

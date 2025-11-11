# Discord AI Bot

這是一個 Discord 機器人，可以自動發送 Pixiv 高人氣圖片（超過 5000 收藏）。

## � 快速開始（3 分鐘）

### 1. 獲取必要的 Token

- 📖 [如何獲取 Discord Token](./GET_TOKEN_GUIDE.md)
- 📸 [如何獲取 Pixiv Token](./GET_PIXIV_TOKEN_GUIDE.md)

### 2. 部署到 Replit（推薦）⭐

**無需服務器，5 分鐘搞定！**

1. 進入 [Replit.com](https://replit.com)
2. 用 GitHub 賬戶登錄
3. 點擊 **"+ Create"** → 選擇 **"Python"**
4. 在終端運行：`git clone https://github.com/singitsck/discord-ai.git .`
5. 安裝依賴：`pip install -r requirements.txt`
6. 設置環境變數（點擊 🔒 Secrets 按鈕）
7. 點擊 **"Run"** 啟動

👉 [詳細 Replit 部署指南](./REPLIT_SETUP.md)

### 3. 在本地運行

```bash
# 克隆倉庫
git clone https://github.com/singitsck/discord-ai.git
cd discord-ai

# 建立 .env 文件
cp .env.example .env
nano .env  # 填入你的 Token

# 安裝依賴
pip install -r requirements.txt

# 運行
python src/main.py
```

## 🎮 使用命令

在 Discord 中輸入：

| 命令 | 功能 |
|------|------|
| `$hello` | 打個招呼 |
| `$pixiv` | 發送 Pixiv 高人氣圖片 |
| `$help` | 顯示幫助 |

## 📝 環境變數

| 變數 | 說明 | 獲取方法 |
|------|------|---------|
| `TOKEN` | Discord Bot Token | [GET_TOKEN_GUIDE.md](./GET_TOKEN_GUIDE.md) |
| `DISCORD_CHANNEL_ID` | 頻道 ID（用於自動發送） | Discord 右鍵頻道 → 複製 ID |
| `PIXIV_REFRESH_TOKEN` | Pixiv 令牌 | [GET_PIXIV_TOKEN_GUIDE.md](./GET_PIXIV_TOKEN_GUIDE.md) |

## � 完整指南

- 🚀 **[Replit 部署](./REPLIT_SETUP.md)** - 最簡單的部署方式
- 📖 **[Discord Token 獲取](./GET_TOKEN_GUIDE.md)** 
- 📸 **[Pixiv Token 獲取](./GET_PIXIV_TOKEN_GUIDE.md)**
- 🔗 **[所有指南](./GUIDES.md)**

## ✨ 功能特性

- ✅ 自動發送 Pixiv 高人氣圖片（5000+ 收藏）
- ✅ Discord 命令交互（$hello, $pixiv, $help）
- ✅ 保活機制（24/7 運行）
- ✅ 簡單部署（Replit 一鍵搞定）
- ✅ 自動測試（GitHub Actions）

## 🛠️ 技術棧

- Python 3.9+
- discord.py 1.7.3+
- pixivpy3
- Flask（保活服務）

## 📊 項目結構

```
discord-ai/
├── src/
│   ├── main.py              # 主程式
│   ├── pixiv_crawler.py     # Pixiv 爬蟲
│   └── keep_alive.py        # 保活服務
├── .github/workflows/
│   └── tests.yml            # 自動測試
├── requirements.txt         # 依賴
├── Dockerfile              # Docker 配置（可選）
├── REPLIT_SETUP.md         # ⭐ Replit 部署指南
├── GET_TOKEN_GUIDE.md      # Discord Token 指南
├── GET_PIXIV_TOKEN_GUIDE.md # Pixiv Token 指南
└── README.md               # 本文件
```

## 🆘 遇到問題？

### Bot 無法連接
- 檢查 `TOKEN` 是否正確 → [GET_TOKEN_GUIDE.md](./GET_TOKEN_GUIDE.md)
- 確認 Bot 已添加到你的 Discord 服務器
- 查看日誌輸出是否有錯誤

### 無法獲取 Pixiv 圖片
- 檢查 `PIXIV_REFRESH_TOKEN` 是否有效
- Token 可能已過期，需要重新生成 → [GET_PIXIV_TOKEN_GUIDE.md](./GET_PIXIV_TOKEN_GUIDE.md)

### Replit 相關問題
- 查看 [Replit 部署指南](./REPLIT_SETUP.md) 的 FAQ 部分
- 檢查終端是否顯示錯誤信息

## 📖 更多資源

- [Discord.py 文檔](https://discordpy.readthedocs.io/)
- [Replit 文檔](https://docs.replit.com/)
- [Pixiv 官方網站](https://www.pixiv.net)

### 部署失敗

詳見 [DEPLOY_GUIDE.md#故障排查](./DEPLOY_GUIDE.md#故障排查)

## 📚 相關資源

- [Discord Developer Portal](https://discord.com/developers/applications)
- [Discord.py 文檔](https://discordpy.readthedocs.io/)
- [Pixiv 官方網站](https://www.pixiv.net)
- [GitHub Actions 文檔](https://docs.github.com/en/actions)
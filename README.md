# UAPI Agent Skills

[![skills.sh](https://skills.sh/b/AxT-Team/uapi-agent-skills)](https://skills.sh/AxT-Team/uapi-agent-skills)
[![GitHub](https://img.shields.io/github/stars/AxT-Team/uapi-agent-skills?style=social)](https://github.com/AxT-Team/uapi-agent-skills)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

> Official Agent Skills for the [uapis.cn](https://uapis.cn) public API
> platform. **115 single-endpoint skills**, each one wrapping a single
> UAPI HTTP operation so an AI agent can pick exactly the tool it needs.

## English summary

This repository ships **115 [Agent Skills](https://agentskills.io)** that map
1-to-1 to endpoints of the [UAPI](https://uapis.cn) public API platform
(network lookups, text utilities, image processing, social-platform queries,
translation, search, weather, time, OCR, and more).

Install with the [`skills`](https://skills.sh) CLI by vercel-labs:

```bash
# Browse without installing
npx skills add AxT-Team/uapi-agent-skills --list

# Install a single endpoint
npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-weather

# Install everything globally
npx skills add AxT-Team/uapi-agent-skills --all -g
```

After installing, your AI agent (Claude Code, Codex, Cursor, OpenCode, Gemini,
…) will have a pre-validated tool definition for that UAPI endpoint —
including parameters, default values, response schema, and rate-limit
guidance.

See [`AGENTS.md`](./AGENTS.md) for the full agent-facing playbook, or browse
the [uapis.cn docs](https://uapis.cn/docs/api-reference/introduction) for the
underlying REST reference.

## 中文说明

这个仓库包含 115 个单接口 skill，每个 skill 只对应一个 UAPI 接口。

如果你只想让 AI 使用某一个具体接口，可以直接在下面按分类展开，找到对应的 skill 后复制安装命令。


### 常用工具

<details>
<summary>展开查看 常用工具</summary>

<details>
<summary>Adcode 国内外行政区域查询</summary>

- Skill：`uapi-get-misc-district`
- 接口：`GET /misc/district`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-district`

</details>

<details>
<summary>查询世界时间</summary>

- Skill：`uapi-get-misc-worldtime`
- 接口：`GET /misc/worldtime`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-worldtime`

</details>

<details>
<summary>查询农历时间</summary>

- Skill：`uapi-get-misc-lunartime`
- 接口：`GET /misc/lunartime`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-lunartime`

</details>

<details>
<summary>查询历史天气</summary>

- Skill：`uapi-get-misc-weather-history`
- 接口：`GET /misc/weather/history`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-weather-history`

</details>

<details>
<summary>查询天气</summary>

- Skill：`uapi-get-misc-weather`
- 接口：`GET /misc/weather`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-weather`

</details>

<details>
<summary>查询快递物流信息</summary>

- Skill：`uapi-get-misc-tracking-query`
- 接口：`GET /misc/tracking/query`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-tracking-query`

</details>

<details>
<summary>查询手机归属地</summary>

- Skill：`uapi-get-misc-phoneinfo`
- 接口：`GET /misc/phoneinfo`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-phoneinfo`

</details>

<details>
<summary>查询热榜</summary>

- Skill：`uapi-get-misc-hotboard`
- 接口：`GET /misc/hotboard`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-hotboard`

</details>

<details>
<summary>查询电影票房</summary>

- Skill：`uapi-get-misc-movie-box-office`
- 接口：`GET /misc/movie-box-office`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-movie-box-office`

</details>

<details>
<summary>查询节假日与万年历</summary>

- Skill：`uapi-get-misc-holiday-calendar`
- 接口：`GET /misc/holiday-calendar`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-holiday-calendar`

</details>

<details>
<summary>电影收视排行查询</summary>

- Skill：`uapi-get-misc-movie-rating-rank`
- 接口：`GET /misc/movie-rating-rank`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-movie-rating-rank`

</details>

<details>
<summary>程序员历史上的今天</summary>

- Skill：`uapi-get-history-programmer-today`
- 接口：`GET /history/programmer/today`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-history-programmer-today`

</details>

<details>
<summary>程序员历史事件</summary>

- Skill：`uapi-get-history-programmer`
- 接口：`GET /history/programmer`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-history-programmer`

</details>

<details>
<summary>获取支持的快递公司列表</summary>

- Skill：`uapi-get-misc-tracking-carriers`
- 接口：`GET /misc/tracking/carriers`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-tracking-carriers`

</details>

<details>
<summary>计算两个日期之间的时间差值</summary>

- Skill：`uapi-post-misc-date-diff`
- 接口：`POST /misc/date-diff`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-misc-date-diff`

</details>

<details>
<summary>识别快递公司</summary>

- Skill：`uapi-get-misc-tracking-detect`
- 接口：`GET /misc/tracking/detect`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-tracking-detect`

</details>

<details>
<summary>转换时间戳 (旧版，推荐使用/convert/unixtime)</summary>

- Skill：`uapi-get-misc-timestamp`
- 接口：`GET /misc/timestamp`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-timestamp`

</details>

<details>
<summary>随机数生成</summary>

- Skill：`uapi-get-misc-randomnumber`
- 接口：`GET /misc/randomnumber`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-misc-randomnumber`

</details>


</details>

### 图片处理

<details>
<summary>展开查看 图片处理</summary>

<details>
<summary>SVG转图片</summary>

- Skill：`uapi-post-image-svg`
- 接口：`POST /image/svg`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-image-svg`

</details>

<details>
<summary>图片抠图（背景移除）</summary>

- Skill：`uapi-post-image-matting`
- 接口：`POST /image/matting`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-image-matting`

</details>

<details>
<summary>图片敏感检测</summary>

- Skill：`uapi-post-image-nsfw`
- 接口：`POST /image/nsfw`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-image-nsfw`

</details>

<details>
<summary>图片转 Base64</summary>

- Skill：`uapi-get-image-tobase64`
- 接口：`GET /image/tobase64`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-image-tobase64`

</details>

<details>
<summary>必应壁纸</summary>

- Skill：`uapi-get-image-bing-daily`
- 接口：`GET /image/bing-daily`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-image-bing-daily`

</details>

<details>
<summary>无损压缩图片</summary>

- Skill：`uapi-post-image-compress`
- 接口：`POST /image/compress`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-image-compress`

</details>

<details>
<summary>查询必应壁纸历史</summary>

- Skill：`uapi-get-image-bing-daily-history`
- 接口：`GET /image/bing-daily/history`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-image-bing-daily-history`

</details>

<details>
<summary>生成二维码</summary>

- Skill：`uapi-get-image-qrcode`
- 接口：`GET /image/qrcode`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-image-qrcode`

</details>

<details>
<summary>生成你们怎么不说话了表情包</summary>

- Skill：`uapi-post-image-speechless`
- 接口：`POST /image/speechless`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-image-speechless`

</details>

<details>
<summary>生成摸摸头GIF</summary>

- Skill：`uapi-post-image-motou`
- 接口：`POST /image/motou`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-image-motou`

</details>

<details>
<summary>生成摸摸头GIF (QQ号)</summary>

- Skill：`uapi-get-image-motou`
- 接口：`GET /image/motou`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-image-motou`

</details>

<details>
<summary>获取Gravatar头像</summary>

- Skill：`uapi-get-avatar-gravatar`
- 接口：`GET /avatar/gravatar`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-avatar-gravatar`

</details>

<details>
<summary>解码并缩放图片</summary>

- Skill：`uapi-post-image-decode`
- 接口：`POST /image/decode`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-image-decode`

</details>

<details>
<summary>通用 OCR 文字识别</summary>

- Skill：`uapi-post-image-ocr`
- 接口：`POST /image/ocr`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-image-ocr`

</details>

<details>
<summary>通过Base64编码上传图片</summary>

- Skill：`uapi-post-image-frombase64`
- 接口：`POST /image/frombase64`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-image-frombase64`

</details>


</details>

### 文本处理

<details>
<summary>展开查看 文本处理</summary>

<details>
<summary>AES 加密</summary>

- Skill：`uapi-post-text-aes-encrypt`
- 接口：`POST /text/aes/encrypt`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-aes-encrypt`

</details>

<details>
<summary>AES 解密</summary>

- Skill：`uapi-post-text-aes-decrypt`
- 接口：`POST /text/aes/decrypt`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-aes-decrypt`

</details>

<details>
<summary>AES高级加密</summary>

- Skill：`uapi-post-text-aes-encrypt-advanced`
- 接口：`POST /text/aes/encrypt-advanced`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-aes-encrypt-advanced`

</details>

<details>
<summary>AES高级解密</summary>

- Skill：`uapi-post-text-aes-decrypt-advanced`
- 接口：`POST /text/aes/decrypt-advanced`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-aes-decrypt-advanced`

</details>

<details>
<summary>Base64 编码</summary>

- Skill：`uapi-post-text-base64-encode`
- 接口：`POST /text/base64/encode`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-base64-encode`

</details>

<details>
<summary>Base64 解码</summary>

- Skill：`uapi-post-text-base64-decode`
- 接口：`POST /text/base64/decode`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-base64-decode`

</details>

<details>
<summary>MD5 哈希</summary>

- Skill：`uapi-get-text-md5`
- 接口：`GET /text/md5`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-text-md5`

</details>

<details>
<summary>MD5 哈希 (POST)</summary>

- Skill：`uapi-post-text-md5`
- 接口：`POST /text/md5`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-md5`

</details>

<details>
<summary>MD5 校验</summary>

- Skill：`uapi-post-text-md5-verify`
- 接口：`POST /text/md5/verify`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-md5-verify`

</details>

<details>
<summary>Markdown 转 HTML</summary>

- Skill：`uapi-post-text-markdown-to-html`
- 接口：`POST /text/markdown-to-html`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-markdown-to-html`

</details>

<details>
<summary>Markdown 转 PDF</summary>

- Skill：`uapi-post-text-markdown-to-pdf`
- 接口：`POST /text/markdown-to-pdf`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-markdown-to-pdf`

</details>

<details>
<summary>文本分析</summary>

- Skill：`uapi-post-text-analyze`
- 接口：`POST /text/analyze`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-analyze`

</details>

<details>
<summary>格式转换</summary>

- Skill：`uapi-post-text-convert`
- 接口：`POST /text/convert`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-text-convert`

</details>


</details>

### 网络工具

<details>
<summary>展开查看 网络工具</summary>

<details>
<summary>Ping 主机</summary>

- Skill：`uapi-get-network-ping`
- 接口：`GET /network/ping`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-network-ping`

</details>

<details>
<summary>Ping 我的 IP</summary>

- Skill：`uapi-get-network-pingmyip`
- 接口：`GET /network/pingmyip`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-network-pingmyip`

</details>

<details>
<summary>执行DNS解析查询</summary>

- Skill：`uapi-get-network-dns`
- 接口：`GET /network/dns`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-network-dns`

</details>

<details>
<summary>查询 IP</summary>

- Skill：`uapi-get-network-ipinfo`
- 接口：`GET /network/ipinfo`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-network-ipinfo`

</details>

<details>
<summary>查询域名ICP备案信息</summary>

- Skill：`uapi-get-network-icp`
- 接口：`GET /network/icp`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-network-icp`

</details>

<details>
<summary>查询域名的WHOIS注册信息</summary>

- Skill：`uapi-get-network-whois`
- 接口：`GET /network/whois`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-network-whois`

</details>

<details>
<summary>查询我的 IP</summary>

- Skill：`uapi-get-network-myip`
- 接口：`GET /network/myip`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-network-myip`

</details>

<details>
<summary>检查URL的可访问性状态</summary>

- Skill：`uapi-get-network-urlstatus`
- 接口：`GET /network/urlstatus`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-network-urlstatus`

</details>

<details>
<summary>检查域名在微信中的访问状态</summary>

- Skill：`uapi-get-network-wxdomain`
- 接口：`GET /network/wxdomain`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-network-wxdomain`

</details>

<details>
<summary>端口扫描</summary>

- Skill：`uapi-get-network-portscan`
- 接口：`GET /network/portscan`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-network-portscan`

</details>


</details>

### 游戏相关

<details>
<summary>展开查看 游戏相关</summary>

<details>
<summary>Epic 免费游戏</summary>

- Skill：`uapi-get-game-epic-free`
- 接口：`GET /game/epic-free`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-game-epic-free`

</details>

<details>
<summary>Minecraft 最新版本</summary>

- Skill：`uapi-get-game-minecraft-version`
- 接口：`GET /game/minecraft/version`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-game-minecraft-version`

</details>

<details>
<summary>搜索 MC Mod/插件</summary>

- Skill：`uapi-get-game-minecraft-mods`
- 接口：`GET /game/minecraft/mods`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-game-minecraft-mods`

</details>

<details>
<summary>查询 MC 基岩版服务器</summary>

- Skill：`uapi-get-game-minecraft-bedrockstatus`
- 接口：`GET /game/minecraft/bedrockstatus`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-game-minecraft-bedrockstatus`

</details>

<details>
<summary>查询 MC 曾用名</summary>

- Skill：`uapi-get-game-minecraft-historyid`
- 接口：`GET /game/minecraft/historyid`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-game-minecraft-historyid`

</details>

<details>
<summary>查询 MC 服务器</summary>

- Skill：`uapi-get-game-minecraft-serverstatus`
- 接口：`GET /game/minecraft/serverstatus`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-game-minecraft-serverstatus`

</details>

<details>
<summary>查询 MC 玩家</summary>

- Skill：`uapi-get-game-minecraft-userinfo`
- 接口：`GET /game/minecraft/userinfo`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-game-minecraft-userinfo`

</details>

<details>
<summary>查询 Steam 游戏服务器</summary>

- Skill：`uapi-get-game-steam-servers`
- 接口：`GET /game/steam/servers`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-game-steam-servers`

</details>

<details>
<summary>查询 Steam 用户</summary>

- Skill：`uapi-get-game-steam-summary`
- 接口：`GET /game/steam/summary`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-game-steam-summary`

</details>


</details>

### 社交平台

<details>
<summary>展开查看 社交平台</summary>

<details>
<summary>查询 B站投稿</summary>

- Skill：`uapi-get-social-bilibili-archives`
- 接口：`GET /social/bilibili/archives`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-social-bilibili-archives`

</details>

<details>
<summary>查询 B站用户</summary>

- Skill：`uapi-get-social-bilibili-userinfo`
- 接口：`GET /social/bilibili/userinfo`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-social-bilibili-userinfo`

</details>

<details>
<summary>查询 B站直播间</summary>

- Skill：`uapi-get-social-bilibili-liveroom`
- 接口：`GET /social/bilibili/liveroom`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-social-bilibili-liveroom`

</details>

<details>
<summary>查询 B站视频</summary>

- Skill：`uapi-get-social-bilibili-videoinfo`
- 接口：`GET /social/bilibili/videoinfo`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-social-bilibili-videoinfo`

</details>

<details>
<summary>查询 B站评论</summary>

- Skill：`uapi-get-social-bilibili-replies`
- 接口：`GET /social/bilibili/replies`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-social-bilibili-replies`

</details>

<details>
<summary>查询 GitHub 仓库</summary>

- Skill：`uapi-get-github-repo`
- 接口：`GET /github/repo`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-github-repo`

</details>

<details>
<summary>查询 GitHub 用户信息</summary>

- Skill：`uapi-get-github-user`
- 接口：`GET /github/user`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-github-user`

</details>

<details>
<summary>查询 QQ 信息</summary>

- Skill：`uapi-get-social-qq-userinfo`
- 接口：`GET /social/qq/userinfo`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-social-qq-userinfo`

</details>

<details>
<summary>查询 QQ 群信息</summary>

- Skill：`uapi-get-social-qq-groupinfo`
- 接口：`GET /social/qq/groupinfo`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-social-qq-groupinfo`

</details>


</details>

### 美食菜谱

<details>
<summary>展开查看 美食菜谱</summary>

<details>
<summary>菜谱搜索</summary>

- Skill：`uapi-get-food-recipe`
- 接口：`GET /food/recipe`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-food-recipe`

</details>

<details>
<summary>菜谱详情</summary>

- Skill：`uapi-get-food-recipe-detail`
- 接口：`GET /food/recipe/detail`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-food-recipe-detail`

</details>

<details>
<summary>食材搜索</summary>

- Skill：`uapi-get-food-ingredient`
- 接口：`GET /food/ingredient`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-food-ingredient`

</details>

<details>
<summary>食材营养详情</summary>

- Skill：`uapi-get-food-ingredient-detail`
- 接口：`GET /food/ingredient/detail`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-food-ingredient-detail`

</details>


</details>

### 随机内容

<details>
<summary>展开查看 随机内容</summary>

<details>
<summary>答案之书</summary>

- Skill：`uapi-get-answerbook-ask`
- 接口：`GET /answerbook/ask`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-answerbook-ask`

</details>

<details>
<summary>答案之书 (POST)</summary>

- Skill：`uapi-post-answerbook-ask`
- 接口：`POST /answerbook/ask`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-answerbook-ask`

</details>

<details>
<summary>随机图片</summary>

- Skill：`uapi-get-random-image`
- 接口：`GET /random/image`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-random-image`

</details>

<details>
<summary>随机字符串</summary>

- Skill：`uapi-get-random-string`
- 接口：`GET /random/string`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-random-string`

</details>


</details>

### 翻译能力

<details>
<summary>展开查看 翻译能力</summary>

<details>
<summary>AI智能翻译</summary>

- Skill：`uapi-post-ai-translate`
- 接口：`POST /ai/translate`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-ai-translate`

</details>

<details>
<summary>AI翻译配置</summary>

- Skill：`uapi-get-ai-translate-languages`
- 接口：`GET /ai/translate/languages`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-ai-translate-languages`

</details>

<details>
<summary>流式翻译（中英互译）</summary>

- Skill：`uapi-post-translate-stream`
- 接口：`POST /translate/stream`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-translate-stream`

</details>

<details>
<summary>翻译</summary>

- Skill：`uapi-post-translate-text`
- 接口：`POST /translate/text`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-translate-text`

</details>


</details>

### 网页解析

<details>
<summary>展开查看 网页解析</summary>

<details>
<summary>提取网页元数据</summary>

- Skill：`uapi-get-webparse-metadata`
- 接口：`GET /webparse/metadata`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-webparse-metadata`

</details>

<details>
<summary>提取网页图片</summary>

- Skill：`uapi-get-webparse-extractimages`
- 接口：`GET /webparse/extractimages`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-webparse-extractimages`

</details>

<details>
<summary>网页转 Markdown</summary>

- Skill：`uapi-post-web-tomarkdown-async`
- 接口：`POST /web/tomarkdown/async`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-web-tomarkdown-async`

</details>

<details>
<summary>转换任务状态</summary>

- Skill：`uapi-get-web-tomarkdown-async-status`
- 接口：`GET /web/tomarkdown/async/{task_id}`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-web-tomarkdown-async-status`

</details>


</details>

### 水印与 AIGC 标识

<details>
<summary>展开查看 水印与 AIGC 标识</summary>

<details>
<summary>提取图片隐水印</summary>

- Skill：`uapi-post-watermark-decode`
- 接口：`POST /watermark/decode`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-watermark-decode`

</details>

<details>
<summary>添加 AI 生成内容标识</summary>

- Skill：`uapi-post-watermark-label`
- 接口：`POST /watermark/label`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-watermark-label`

</details>

<details>
<summary>添加图片隐水印</summary>

- Skill：`uapi-post-watermark-embed`
- 接口：`POST /watermark/embed`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-watermark-embed`

</details>

<details>
<summary>生成 AIGC 服务提供者编码</summary>

- Skill：`uapi-post-watermark-producer-code`
- 接口：`POST /watermark/producer-code`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-watermark-producer-code`

</details>


</details>

### Clipzy 在线剪贴板

<details>
<summary>展开查看 Clipzy 在线剪贴板</summary>

<details>
<summary>步骤1：上传加密数据</summary>

- Skill：`uapi-post-clipzy-store`
- 接口：`POST /api/store`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-clipzy-store`

</details>

<details>
<summary>步骤2 (方法一): 获取加密数据</summary>

- Skill：`uapi-get-clipzy-get`
- 接口：`GET /api/get`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-clipzy-get`

</details>

<details>
<summary>步骤2 (方法二): 获取原始文本</summary>

- Skill：`uapi-get-clipzy-raw`
- 接口：`GET /api/raw/{id}`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-clipzy-raw`

</details>


</details>

### 词典查询

<details>
<summary>展开查看 词典查询</summary>

<details>
<summary>单词发音</summary>

- Skill：`uapi-get-dictionary-audio`
- 接口：`GET /dictionary/audio`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-dictionary-audio`

</details>

<details>
<summary>单词查询</summary>

- Skill：`uapi-get-dictionary-lookup`
- 接口：`GET /dictionary/lookup`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-dictionary-lookup`

</details>

<details>
<summary>词典推荐语</summary>

- Skill：`uapi-get-dictionary-suggest`
- 接口：`GET /dictionary/suggest`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-dictionary-suggest`

</details>


</details>

### 敏感词识别

<details>
<summary>展开查看 敏感词识别</summary>

<details>
<summary>分析敏感词</summary>

- Skill：`uapi-post-sensitive-word-analyze`
- 接口：`POST /sensitive-word/analyze`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-sensitive-word-analyze`

</details>

<details>
<summary>敏感词分析 (GET)</summary>

- Skill：`uapi-get-sensitive-word-analyze-query`
- 接口：`GET /sensitive-word/analyze-query`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-sensitive-word-analyze-query`

</details>

<details>
<summary>敏感词检测（快速）</summary>

- Skill：`uapi-post-sensitive-word-quick-check`
- 接口：`POST /text/profanitycheck`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-sensitive-word-quick-check`

</details>


</details>

### 格式转换

<details>
<summary>展开查看 格式转换</summary>

<details>
<summary>JSON 格式化</summary>

- Skill：`uapi-post-convert-json`
- 接口：`POST /convert/json`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-convert-json`

</details>

<details>
<summary>时间戳转换</summary>

- Skill：`uapi-get-convert-unixtime`
- 接口：`GET /convert/unixtime`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-convert-unixtime`

</details>


</details>

### 每日内容

<details>
<summary>展开查看 每日内容</summary>

<details>
<summary>每日单词</summary>

- Skill：`uapi-get-daily-word`
- 接口：`GET /daily/word`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-daily-word`

</details>

<details>
<summary>每日新闻图</summary>

- Skill：`uapi-get-daily-news-image`
- 接口：`GET /daily/news-image`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-daily-news-image`

</details>


</details>

### 语录内容

<details>
<summary>展开查看 语录内容</summary>

<details>
<summary>一言</summary>

- Skill：`uapi-get-saying`
- 接口：`GET /saying`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-saying`

</details>

<details>
<summary>一言（随机/每日/场景/此刻）</summary>

- Skill：`uapi-get-saying-random`
- 接口：`GET /saying/random`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-saying-random`

</details>


</details>

### 状态查询

<details>
<summary>展开查看 状态查询</summary>

<details>
<summary>获取API端点使用统计</summary>

- Skill：`uapi-get-status-usage`
- 接口：`GET /status/usage`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-status-usage`

</details>

<details>
<summary>限流状态</summary>

- Skill：`uapi-get-status-ratelimit`
- 接口：`GET /status/ratelimit`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-status-ratelimit`

</details>


</details>

### 智能搜索

<details>
<summary>展开查看 智能搜索</summary>

<details>
<summary>搜索引擎配置</summary>

- Skill：`uapi-get-search-engines`
- 接口：`GET /search/engines`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-search-engines`

</details>

<details>
<summary>智能搜索</summary>

- Skill：`uapi-post-search-aggregate`
- 接口：`POST /search/aggregate`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-search-aggregate`

</details>


</details>

### AI 与模型

<details>
<summary>展开查看 AI 与模型</summary>

<details>
<summary>查询 AI 模型列表</summary>

- Skill：`uapi-get-ai-models`
- 接口：`GET /ai/models`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-get-ai-models`

</details>


</details>

### 代码执行

<details>
<summary>展开查看 代码执行</summary>

<details>
<summary>在线运行代码</summary>

- Skill：`uapi-post-execution-run`
- 接口：`POST /execution/run`
- 安装命令：`npx skills add AxT-Team/uapi-agent-skills --skill uapi-post-execution-run`

</details>


</details>

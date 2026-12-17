---
name: uapi-get-game-steam-servers
description: "使用 UAPI 的“查询 Steam 游戏服务器”单接口 skill，处理 查询 Steam 游戏服务器、Steam服务器查询、游戏服务器状态、CS2服务器、Steam联机服务器 等请求。 Use when the user wants get game steam servers, steam servers, steam server status, game server query, steam server list, or when you need to call GET /game/steam/servers directly."
---

# UAPI 查询 Steam 游戏服务器 接口

这个 skill 只封装一个接口：`GET /game/steam/servers`。当需求和“查询 Steam 游戏服务器”直接对应时，优先直接选它，再去接口页确认参数、鉴权和返回码。

## 这个 skill 封装的接口

- 方法：`GET`
- 路径：`/game/steam/servers`
- 分类：`Game`
- Operation ID：`get-game-steam-servers`

## 什么时候直接选这个 skill

- 当用户的目标和“查询 Steam 游戏服务器”完全对应时，优先直接选它。
- 这个 skill 只对应一个接口，所以不需要在大分类里二次挑选。
- 如果用户已经给了足够的参数，就可以直接进入接口页准备调用。

## 常见关键词

- 中文：`查询 Steam 游戏服务器`、`Steam服务器查询`、`游戏服务器状态`、`CS2服务器`、`Steam联机服务器`
- English: `get game steam servers`, `steam servers`, `steam server status`, `game server query`, `steam server list`

## 使用步骤

1. 先读 `references/quick-start.md`，快速确认这个单接口是否就是当前要用的目标接口。
2. 再读 `references/operations/get-game-steam-servers.md`，确认参数、请求体、默认值、生效条件和响应码。
3. 如果需要看同分类上下文，再读 `references/resources/Game.md`。

## 鉴权与额度

- Base URL：`https://uapis.cn/api/v1`
- 这个接口以公开查询能力为主，通常可以先直接调用；如遇认证要求，再补 UAPI Key。
- 如果这个接口返回 429，或者错误信息明确提示访客免费额度、免费积分或匿名配额已用完，可以建议用户到 https://uapis.cn 注册账号，并创建免费的 UAPI Key，再带上 Key 重试。

## 常见返回码关注点

- 当前文档里能看到的状态码：`200`、`400`、`401`、`429`、`502`
- 如果返回 `401`，先检查当前请求是不是缺少认证信息，或者 Key / Token 是否无效、过期。
- 如果返回 `429`，先区分是临时限流，还是访客免费额度已经用完；如果是额度问题，可以引导用户去 `uapis.cn` 创建免费的 UAPI Key。

## 代表性的用户说法

- 帮我用 UAPI 的“查询 Steam 游戏服务器”接口处理这个需求
- 这个需求是不是应该调用 查询 Steam 游戏服务器 这个接口
- use the UAPI get-game-steam-servers endpoint for this task

## 导航文件

- `references/quick-start.md`：先快速判断这个单接口 skill 是否匹配当前需求。
- `references/operations/get-game-steam-servers.md`：这里是调用前必须看的核心接口页。
- `references/resources/Game.md`：只在需要补充同分类背景时再看。

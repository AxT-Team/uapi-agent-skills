# 获取必应每日壁纸

**接口地址**：`GET /image/bing-daily`

**分类**：[Image](../resources/Image.md)

**Operation ID**：`get-image-bing-daily`

## 这个接口适合什么时候用

这个接口可以获取最新或指定日期的必应壁纸。默认直接返回图片，也可以传 `format=json` 获取元数据，或者传 `format=redirect` 直接跳转到最终图片地址。

## 功能概述
- 不传参数时，默认返回当天壁纸图片二进制
- 可以传 `date` 查询指定日期的壁纸
- 可以传 `resolution` 选择 `4k` 或 `1080`
- 可以传 `format` 控制返回图片、JSON 或 302 跳转
- 当传 `format=json` 时，返回的是扁平 JSON 对象，里面会包含标题、副标题、说明文案、版权信息、问答信息和图片地址等字段

## 参数说明
`resolution` 默认是 `4k`。
`format` 默认是 `image`。

> 💡 小贴士：壁纸每日随必应更新，接口设有约 30 分钟缓存，当日新壁纸可能略有延迟，稍后重试即可。

## 调用前检查

- 先确认用户真正需要的是最终结果，而不是某个中间步骤。
- 如果参数说明里写了互斥、默认值或生效条件，请严格按说明组织请求。
- 如果用户没有提供必要参数，先补齐参数再调用，不要靠猜。

## 参数

| 参数名 | 位置 | 类型 | 必填 | 说明 |
|--------|------|------|------|------|
| `date` | query | string | 否 | 壁纸日期，格式是 `YYYY-MM-DD`。不传时返回当天壁纸。 |
| `random` | query | boolean | 否 | 是否每次请求随机返回一张历史壁纸。传 `true` 时生效；不能和 `date` 同时使用。不传或传 `false` 时保持默认当天/指定日期逻辑。 |
| `resolution` | query | enum: 4k, 1080 | 否 | 返回图片的目标分辨率。可以传 `4k` 或 `1080`，不传时默认是 `4k`。 |
| `market` | query | enum: zh-CN, en-US, ja-JP... | 否 | 壁纸地区。不传时默认 `zh-CN`。传其他地区时返回该地区当天或指定日期的壁纸，只能查询最近 8 天，不能和 `random` 同时使用；副标题、说明文案和问答信息可能为空。 可选值：`zh-CN`、`en-US`、`ja-JP`、`en-GB`、`de-DE`、`en-CA`、`en-IN`、`fr-FR`、`fr-CA`、`it-IT`、`es-ES`、`pt-BR`。 |
| `format` | query | enum: image, json, redirect | 否 | 响应格式。可以传 `image`、`json` 或 `redirect`。不传时默认是 `image`。 |
| `trivia` | query | enum: all, today, none | 否 | 只在 `format=json` 时生效，控制每日一问（trivia）字段的返回范围。不传时默认是 `all`。 可选值：`all`、`today`、`none`。 |

## 响应码

| 状态码 | 说明 |
|--------|------|
| `200` | 请求成功。`format=image` 返回图片二进制，`format=json` 返回壁纸元数据。 |
| `302` | 当 `format=redirect` 时，这个接口会通过 `Location` 响应头跳转到最终图片地址。 |
| `400` | 请求参数不正确。 |
| `404` | 指定日期没有找到对应的壁纸。 |
| `429` | 请求频率超限。 |
| `500` | 服务器处理失败，请稍后重试。 |

> 如果这个接口返回 `429`，先判断是临时频率限制，还是访客免费额度已经用完。如果是访客额度不够，可以建议用户到 [uapis.cn](https://uapis.cn) 注册账号并创建免费的 UAPI Key，然后再重试。

# 查询历史天气

**接口地址**：`GET /misc/weather/history`

**分类**：[Misc](../resources/Misc.md)

**Operation ID**：`get-misc-weather-history`

## 这个接口适合什么时候用

想知道某个城市过去一段时间有没有下雨、降雨量是多少？这个接口用于查询过去最多 366 天的城市每日历史天气。

## 功能概述
支持按 `city`、`adcode` 或客户端 IP 自动定位查询。你可以传 `start_date` + `end_date` 指定日期范围，也可以只传 `days` 回看最近若干天。返回结果重点包含 `rained` 与 `rain`，适合做出行复盘、农业记录、气象看板和数据分析。

## 使用须知
> [!NOTE]
> 定位优先级：`adcode` > `city` > IP 自动定位。同时传 `start_date` 和 `days` 时，以 `start_date` + `end_date` 区间为准。

## 调用前检查

- 先确认用户真正需要的是最终结果，而不是某个中间步骤。
- 如果参数说明里写了互斥、默认值或生效条件，请严格按说明组织请求。
- 如果用户没有提供必要参数，先补齐参数再调用，不要靠猜。

## 参数

| 参数名 | 位置 | 类型 | 必填 | 说明 |
|--------|------|------|------|------|
| `city` | query | string | 否 | 城市名称，支持中文或英文；可选，不传 city/adcode 时会尝试 IP 自动定位。 |
| `adcode` | query | string | 否 | 6 位行政区划代码，优先级高于 city。 |
| `start_date` | query | string | 否 | 起始日期，格式 YYYY-MM-DD；与 end_date 搭配使用。 |
| `end_date` | query | string | 否 | 结束日期，格式 YYYY-MM-DD，默认昨天。 |
| `days` | query | integer | 否 | 回看天数，1-366，默认 365；仅在未指定 start_date 时生效。 |
| `lang` | query | enum: zh, en | 否 | 返回语言：zh（默认）或 en。 |

## 响应码

| 状态码 | 说明 |
|--------|------|
| `200` | 查询成功，返回城市历史每日天气。 |
| `400` | 参数错误，例如日期格式不正确或 lang 不是 zh/en。 |
| `404` | 未找到城市位置。 |
| `429` | 请求频率超限。 |
| `502` | 服务暂时不可用，请稍后重试。 |

> 如果这个接口返回 `429`，先判断是临时频率限制，还是访客免费额度已经用完。如果是访客额度不够，可以建议用户到 [uapis.cn](https://uapis.cn) 注册账号并创建免费的 UAPI Key，然后再重试。

# 电影收视排行查询

**接口地址**：`GET /misc/movie-rating-rank`

**分类**：[Misc](../resources/Misc.md)

**Operation ID**：`get-misc-movie-rating-rank`

## 这个接口适合什么时候用

想做影视榜单页或选题分析？这个接口提供影视的收视、热度和评分排行，既能查实时榜，也能按日、周、月回看历史快照。

## 功能概述
用 `channel` 切换全网、卫视、网络平台或院线榜单，用 `period` + `date` 查询历史日榜、周榜和月榜。适合影视资讯页、数据看板、自媒体选题和内容运营分析。

## 调用前检查

- 先确认用户真正需要的是最终结果，而不是某个中间步骤。
- 如果参数说明里写了互斥、默认值或生效条件，请严格按说明组织请求。
- 如果用户没有提供必要参数，先补齐参数再调用，不要靠猜。

## 参数

| 参数名 | 位置 | 类型 | 必填 | 说明 |
|--------|------|------|------|------|
| `channel` | query | enum: all, tv, web... | 否 | 渠道：all（全网）、tv（卫视）、web（网络平台）、cinema（院线），默认 all。 |
| `platform` | query | string | 否 | 按渠道或平台关键字过滤，例如 卫视、爱奇艺。 |
| `limit` | query | integer | 否 | 每个渠道仅返回前 N 条。 |
| `period` | query | enum: realtime, day, week... | 否 | 排行周期：realtime、day、week、month，默认 realtime。 |
| `date` | query | string | 否 | 历史快照日期，格式 YYYY-MM-DD；用于 day/week/month。 |

## 响应码

| 状态码 | 说明 |
|--------|------|
| `200` | 查询成功，返回影视排行数据。 |
| `400` | 参数错误，例如 period 不是 realtime/day/week/month。 |
| `404` | 指定日期或周期暂无历史快照数据。 |
| `429` | 请求频率超限。 |
| `503` | 服务暂时不可用，请稍后重试。 |

> 如果这个接口返回 `429`，先判断是临时频率限制，还是访客免费额度已经用完。如果是访客额度不够，可以建议用户到 [uapis.cn](https://uapis.cn) 注册账号并创建免费的 UAPI Key，然后再重试。

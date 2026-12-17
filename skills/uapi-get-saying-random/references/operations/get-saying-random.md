# 一言（随机/每日/场景/此刻）

**接口地址**：`GET /saying/random`

**分类**：[Poem](../resources/Poem.md)

**Operation ID**：`get-saying-random`

## 这个接口适合什么时候用

一言接口，返回一条随机语录。通过 `mode` 参数切换四种返回方式，并支持按来源、分类、标签过滤。

## 四种模式（`mode`）
- **`random`（默认）**：每次调用随机返回一条语录。
- **`daily`**：同一天内返回固定的同一条，适合每日打卡、签到等场景。
- **`recommend`**：配合 `scene` 参数，返回指定场景（如 `night`、`morning`）的语录。
- **`moment`**：根据请求时所处时段，自动返回应景语录。

## 语言控制
语料分中英文两类，可通过 `source` 或 `category` 控制：
- 需要中文：`source` 选「综合句子语料库 / 曹星宇句子集」，或 `category` 选中文分类（如 影视、文学、诗词）。
- 需要英文：`source` 选「Quotable / 英文历史名言」。

## 使用须知
> [!NOTE]
> - `source`、`category`、`tag` 支持多值，用英文逗号 `,` 或分号 `;` 分隔。
> - `scene` 仅在 `mode=recommend` 时生效且必填，其他模式下会被忽略。
> - 请求示例：
>   - 随机：`GET /api/v1/saying/random`
>   - 每日：`GET /api/v1/saying/random?mode=daily`
>   - 场景：`GET /api/v1/saying/random?mode=recommend&scene=night`
>   - 此刻：`GET /api/v1/saying/random?mode=moment`

## 调用前检查

- 先确认用户真正需要的是最终结果，而不是某个中间步骤。
- 如果参数说明里写了互斥、默认值或生效条件，请严格按说明组织请求。
- 如果用户没有提供必要参数，先补齐参数再调用，不要靠猜。

## 参数

| 参数名 | 位置 | 类型 | 必填 | 说明 |
|--------|------|------|------|------|
| `mode` | query | enum: random, daily, recommend... | 否 | 运行模式。不传或 random 为随机一言；可选 daily、recommend、moment。 |
| `scene` | query | enum: dawn, morning, noon... | 否 | 推荐场景。当 mode=recommend 时必填，例如 night、morning、work 等。请从[支持的场景列表](#enum-list)中选择。 可选值：`dawn`、`morning`、`noon`、`afternoon`、`evening`、`night`、`deep-night`、`work`、`coding`、`meeting`、`relax`、`emo`、`philosophy`。 |
| `source` | query | enum: caoxingyu sentence, english historical quotes, quotable... | 否 | 语料来源过滤。支持重复传参，或使用逗号/分号分隔多个值。请从[支持的来源列表](#enum-list)中选择。 可选值：`caoxingyu sentence`、`english historical quotes`、`quotable`、`sentences bundle`。 |
| `category` | query | enum: 诗词, 古诗文, 文学... | 否 | 分类过滤。支持重复传参，或使用逗号/分号分隔多个值。请从[支持的分类列表](#enum-list)中选择。 可选值：`诗词`、`古诗文`、`文学`、`哲学`、`影视`、`动画`、`漫画`、`游戏`、`网络`、`网易云`、`抖机灵`、`原创`、`其他`。 |
| `tag` | query | enum: emo, 上午, 下午... | 否 | 标签过滤。支持重复传参，或使用逗号/分号分隔多个值。请从[支持的标签列表](#enum-list)中选择。 |

## 响应码

| 状态码 | 说明 |
|--------|------|
| `200` | 请求成功。`random` 模式直接返回语录对象；`daily` / `recommend` / `moment` 模式返回带模式信息的包装对象，语录本体在 `item` 字段中。 |
| `400` | 参数无效。通常是由于指定的推荐场景不存在，或者过滤参数格式有误。 |
| `404` | 未找到满足当前过滤条件的语录数据。 |
| `429` | 请求频率超限。 |

> 如果这个接口返回 `429`，先判断是临时频率限制，还是访客免费额度已经用完。如果是访客额度不够，可以建议用户到 [uapis.cn](https://uapis.cn) 注册账号并创建免费的 UAPI Key，然后再重试。

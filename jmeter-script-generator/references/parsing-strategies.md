# 接口文档解析策略

本文件定义不同文档类型的统一解析流程，目标是稳定提取以下字段：
- URL（base + path）
- method
- headers
- params（path/query/body/form-data）
- response schema / status constraints

## 1) OpenAPI / Swagger

优先级：
1. `servers.url`（若缺失则询问用户或使用占位）
2. `paths` 下的 method 节点
3. `parameters`（path/query/header/cookie）
4. `requestBody.content`（尤其 `application/json`）
5. `responses`（优先 `200/201/204`，再看默认响应）

规则：
- 接口唯一键：`<method> <path>`
- summary/description 作为 sampler 展示名来源
- 鉴权优先从 `securitySchemes` + `security` 推断，转为变量占位

## 2) Postman Collection

优先级：
1. collection-level variables
2. item.request.url/method/header/body
3. auth（collection/item 层）
4. item.response（若存在）

规则：
- 先解析 folder 层级，映射到 JMeter 控制器分组
- url 中 `{{var}}` 映射为 `${var}`
- raw JSON body 直接进入 sampler body，保留变量占位

## 3) Markdown / API 文档网页 / 纯文本

策略：
- 使用模式提取：`METHOD /path`、`curl` 片段、JSON 示例块
- 优先识别公共 base URL、鉴权头、通用参数
- 无法确认字段时生成“假设项”，并在 `parsed-apis.md` 标注

输出要求：
- 每个接口都要有“解析置信度”（high/medium/low）
- low 项必须进入“待手工补充”列表

## 4) 多接口批量处理策略

- 先构建接口索引（方法 + 路径去重）
- 再补充每个接口的 header/param/body/response
- 保留原文档顺序；若可识别业务链路，按依赖顺序重排
- 输出时给出：总数、成功数、部分成功数、失败数

## 5) 失败兜底

当文档严重缺失时：
- 仍生成可导入 `.jmx` 骨架
- 所有不确定信息转占位变量
- 在 `parsed-apis.md` 标明“阻塞项”和“最小补充信息”

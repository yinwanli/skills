# 接口字段到 JMeter 组件映射规则

## 基础映射

- `baseUrl/protocol/host/port` -> `HTTP Request Defaults`
- `method + path` -> `HTTP Request` sampler
- 公共 header -> `HTTP Header Manager`（控制器或线程组级）
- cookie/session -> `HTTP Cookie Manager`
- cache 相关 -> `HTTP Cache Manager`

## 参数映射

- path 参数：拼接进 path，并保留变量占位（如 `${user_id}`）
- query 参数：放入 sampler 参数区（名称/值）
- JSON body：放入 `Body Data`
- form-data：按参数键值添加，文件字段标记为待补充

## 鉴权映射

- Bearer Token -> `Authorization: Bearer ${token}`
- API Key(header) -> `X-API-Key: ${api_key}`
- API Key(query) -> sampler query 参数
- Basic Auth -> 优先变量占位，不写死明文凭证

## 断言映射

- 响应码断言：`Response Assertion`（默认 2xx 或文档声明值）
- JSON 字段断言：`JSON Assertion`（有明确业务字段时）
- 错误率/SLA：在 README 中定义阈值并提示后续接入插件或后处理

## 分组建议

- 按 tag/folder/path 前缀建立控制器分组
- 认证类接口置于前置步骤
- 读写接口可分 Thread Group（仅在用户要求时）

## 变量命名规范

- 全部小写下划线：`user_id`, `order_id`, `access_token`
- 环境变量建议前缀：`env_`（如 `env_host`）
- 避免与 JMeter 内置变量冲突

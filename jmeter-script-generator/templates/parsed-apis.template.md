# Parsed APIs Report

## 文档来源
- 来源类型：`<openapi|postman|markdown|text>`
- 来源路径/URL：`<source>`
- 解析时间：`<yyyy-mm-dd hh:mm:ss>`

## 汇总
- 接口总数：`<total>`
- 成功解析：`<ok>`
- 部分成功：`<partial>`
- 失败：`<failed>`

## 接口总览
| # | 方法 | 路径 | 说明 | Sampler 名称 | 状态 |
|---|---|---|---|---|---|
| 1 | GET | /api/users | 用户列表 | GET /api/users | ok |

## 参数映射
| 接口 | 参数位置 | 参数名 | 来源字段 | JMeter 变量 |
|---|---|---|---|---|
| GET /api/users | query | page | parameters.page | `${page}` |

## Header / 鉴权映射
| 接口 | Header | 值来源 | 变量化 |
|---|---|---|---|
| GET /api/users | Authorization | securitySchemes.bearerAuth | `${token}` |

## 响应断言映射
| 接口 | 状态码断言 | JSON 断言 | 备注 |
|---|---|---|---|
| GET /api/users | 200 | `$.code == 0` | 可选 |

## 未完全解析项
- `<method path>`：缺少请求体 schema
- `<method path>`：响应字段定义不完整

## 建议手工微调
1. 校验 host/base path 是否与目标环境一致
2. 补全真实鉴权 token 获取流程
3. 校验 JSON 断言字段路径

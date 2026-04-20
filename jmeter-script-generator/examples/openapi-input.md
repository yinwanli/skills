# OpenAPI 输入示例（节选）

```yaml
openapi: 3.0.1
info:
  title: Demo API
  version: 1.0.0
servers:
  - url: https://api.example.com
paths:
  /api/login:
    post:
      summary: User login
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                username: { type: string }
                password: { type: string }
      responses:
        "200":
          description: ok
  /api/users:
    get:
      summary: Get user list
      parameters:
        - in: query
          name: page
          schema: { type: integer }
      responses:
        "200":
          description: ok
```

## 期望解析结果
- `POST /api/login`
- `GET /api/users`
- baseUrl: `https://api.example.com`
- query 参数：`page`

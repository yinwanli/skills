# Postman Collection 输入示例（节选）

```json
{
  "info": { "name": "Demo Collection", "_postman_id": "demo" },
  "item": [
    {
      "name": "Login",
      "request": {
        "method": "POST",
        "header": [{ "key": "Content-Type", "value": "application/json" }],
        "url": { "raw": "{{base_url}}/api/login", "host": ["{{base_url}}"], "path": ["api", "login"] },
        "body": { "mode": "raw", "raw": "{\"username\":\"{{username}}\",\"password\":\"{{password}}\"}" }
      }
    },
    {
      "name": "Get Users",
      "request": {
        "method": "GET",
        "header": [{ "key": "Authorization", "value": "Bearer {{token}}" }],
        "url": {
          "raw": "{{base_url}}/api/users?page={{page}}",
          "host": ["{{base_url}}"],
          "path": ["api", "users"],
          "query": [{ "key": "page", "value": "{{page}}" }]
        }
      }
    }
  ],
  "variable": [{ "key": "base_url", "value": "https://api.example.com" }]
}
```

## 期望解析结果
- `POST /api/login`
- `GET /api/users`
- collection 变量映射到 JMeter 变量：`{{xxx}} -> ${xxx}`

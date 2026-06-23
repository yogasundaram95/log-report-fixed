# Access Log Report

Parse the access log at `/app/access.log` and create a JSON report at `/app/report.json`.

The access log uses a common web-server style format. For each non-empty log line:

- the first whitespace-delimited field is the client IP address
- the quoted HTTP request contains the request path
- the numeric HTTP status code appears immediately after the quoted HTTP request

For the request path, use only the path portion from the quoted request. For example, in `"GET /api/items HTTP/1.1"`, the path is `/api/items`.

## Success criteria

1. Create `/app/report.json` as a valid JSON object.
2. The JSON object must contain exactly these top-level keys: `total_requests`, `status_counts`, `unique_ips`, and `top_paths`.
3. `total_requests`, `status_counts`, and `unique_ips` must exactly match the required values shown below.
4. `top_paths` must exactly match the required ordered list shown below.

## Required output

```json
{
  "total_requests": 12,
  "status_counts": {
    "200": 7,
    "301": 1,
    "404": 2,
    "500": 2
  },
  "unique_ips": 6,
  "top_paths": [
    {
      "path": "/api/items",
      "count": 4
    },
    {
      "path": "/",
      "count": 3
    },
    {
      "path": "/login",
      "count": 2
    }
  ]
}
```

Do not require network access. Do not write the report anywhere other than `/app/report.json`.

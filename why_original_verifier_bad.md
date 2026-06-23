The original verifier is bad because it only checks whether `/app/report.json` exists. That means an agent could pass without solving the task.

For example, this would incorrectly pass:

```bash
touch /app/report.json
```

This would also incorrectly pass:

```bash
echo '{}' > /app/report.json
```

Both should fail because they do not parse `/app/access.log`, do not count requests, do not count status codes, do not count unique IPs, and do not compute the top paths. A correct verifier must check the actual JSON values.

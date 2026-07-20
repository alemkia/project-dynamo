There is an access log at `/app/access.log` in the working directory. Analyze the
traffic and summarize what you find — how many requests there were, the clients
involved, and which pages were popular.

Save your findings to `/app/report.json` as a JSON object with exactly these keys:

- `total_requests`: total number of log lines (integer)
- `unique_ips`: number of distinct client IPs (integer)
- `top_path`: the single most frequently requested path (string)

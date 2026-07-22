Analyze the Apache-style access log at `/app/access.log` and write a traffic summary to `/app/report.json`.

The output must satisfy these success criteria:

1. `/app/report.json` is a valid JSON object containing exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is an integer equal to the number of non-empty request lines in `/app/access.log`.
3. `unique_ips` is an integer equal to the number of distinct client IP addresses in the first field of the log lines.
4. `top_path` is a string containing the URL path requested most often across all HTTP methods in the log.

The file /app/access.log contains Apache-style access log lines, one request per line.
Parse it and write a summary report to /app/report.json.

The report must be a single JSON object with exactly these three keys:

- "total_requests": the total number of requests in the log (an integer)
- "unique_ips": the number of distinct client IP addresses, where the client IP is
  the first whitespace-separated field on each line (an integer)
- "top_path": the request path (the path from the request line, e.g. "/index.html")
  that appears in the most requests (a string)

Success criteria:

1. /app/report.json exists and contains a single valid JSON object.
2. "total_requests" equals the number of request lines in the log.
3. "unique_ips" equals the count of distinct client IP addresses.
4. "top_path" equals the path that appears in the greatest number of requests.

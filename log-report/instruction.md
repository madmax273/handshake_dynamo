Please analyze the access log file located at `/app/access.log` to compile a traffic report.

Generate a JSON report at the absolute path `/app/report.json` with the following structure:
```json
{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}
```

Your solution will be verified against the following success criteria:
1. The report must be saved as a valid JSON file at the absolute path `/app/report.json`.
2. The report must contain a non-empty JSON object.
3. The report must contain the exact correct values for:
   - `total_requests`: The total number of requests in the access log.
   - `unique_ips`: The number of unique client IP addresses.
   - `top_path`: The most frequently requested URL path.

import re
from datetime import datetime
from urllib.parse import urlparse

log_pattern = re.compile(
    r'^(\S+) \S+ \S+ \[([^\]]+)\] "([^"]*)" (\d{3}) (\S+) "([^"]*)"'
)

def parse_nginx_log(file_path, target_date_str):

    target_dt = datetime.strptime(target_date_str, "%Y%m%d").date()

    domain1_https_count = 0
    total = 0
    success = 0

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:

            m = log_pattern.search(line)
            if not m:
                continue

            ip, time_str, request, status, bytes_sent, referer = m.groups()
            status = int(status)

            log_dt = datetime.strptime(time_str.split(":")[0], "%d/%b/%Y").date()

            if referer != "-":
                parsed = urlparse(referer)
                if parsed.scheme == "https" and parsed.netloc.endswith("domain1.com"):
                    domain1_https_count += 1

            if log_dt == target_dt:
                total += 1
                if 200 <= status < 300:
                    success += 1

    ratio = success / total if total else None

    return domain1_https_count, total, success, ratio
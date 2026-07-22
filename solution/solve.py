import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
REQUEST_PATTERN = re.compile(
    r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(\S+)\s+HTTP/[^\"]+"'
)


def build_report() -> dict[str, int | str]:
    path_counts: Counter[str] = Counter()
    unique_ips: set[str] = set()
    total_requests = 0

    with LOG_PATH.open(encoding="utf-8") as log_file:
        for raw_line in log_file:
            line = raw_line.strip()
            if not line:
                continue

            total_requests += 1
            unique_ips.add(line.split(maxsplit=1)[0])

            match = REQUEST_PATTERN.search(line)
            if match:
                path_counts[match.group(1)] += 1

    top_path = path_counts.most_common(1)[0][0] if path_counts else ""
    return {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": top_path,
    }


def main() -> None:
    report = build_report()
    REPORT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

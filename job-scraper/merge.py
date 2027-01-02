import json
import glob
from datetime import datetime, timezone

def fingerprint(job):
    title = (job.get("title") or "").strip().lower()
    location = (job.get("location") or "").strip().lower()
    return f"{title}|{location}"

files = glob.glob("output/*.json")
all_jobs = []

for path in files:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
        if isinstance(data, list):
            all_jobs.extend(data)
        elif isinstance(data, dict) and "jobs" in data:
            all_jobs.extend(data["jobs"])

seen = set()
merged = []
for job in all_jobs:
    fp = fingerprint(job)
    if fp not in seen:
        seen.add(fp)
        # Ensure posted_date exists; if scraper doesn't provide it, use today
        if not job.get("posted_date"):
            job["posted_date"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        merged.append(job)

output = {
    "last_updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "jobs": merged,
}

with open("jobs.json", "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print(f"Total input: {len(all_jobs)}, after dedupe: {len(merged)}")
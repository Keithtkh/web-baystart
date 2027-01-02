import json
import subprocess

def fetch(city="深圳", recruit_type="intern", limit=50, keyword=None):
    cmd = [
        "jobradar", "search",
        "--city", city,
        "--type", recruit_type,
        "--limit", str(limit),
    ]
    if keyword:
        cmd.extend(["--text", keyword])

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"jobradar failed for {city} / {keyword}:", result.stderr)
        return []

    data = json.loads(result.stdout)
    return data.get("results", [])


def normalize(items):
    jobs = []
    for item in items:
        cities = item.get("cities") or []
        jobs.append({
            "job_id": f"gba::{item.get('id', '')}",
            "title": item.get("title", ""),
            "salary": "",  # jobradar does not provide salary
            "location": ", ".join(cities),
            "url": item.get("url", ""),
            "source": "gba",
            "posted_date": item.get("publish_at") or item.get("first_seen", "")[:10],
        })
    return jobs


if __name__ == "__main__":
    KEYWORDS = ["毕业生"]
    CITIES = ["深圳", "广州"]

    all_items = []
    for city in CITIES:
        for kw in KEYWORDS:
            print(f"Fetching {city} / {kw} ...")
            all_items.extend(fetch(city=city, limit=30, keyword=kw))

    jobs = normalize(all_items)
    with open("gba_jobs.json", "w", encoding="utf-8") as f:
        json.dump(jobs, f, ensure_ascii=False, indent=2)

    print(f"Normalized {len(jobs)} GBA jobs")
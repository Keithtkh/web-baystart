#!/bin/bash
set -e
#source venv/bin/activate
#export JOBRADAR_HOME=/Users/keithtkh/Work/baystart/web-baystart/jobradar_data

cd job-scraper
python main.py --source gov_hk --keyword 'graduate' --pages 3 --detail
sleep 10
python main.py --source gov_hk --keyword '畢業生' --pages 3 --detail
sleep 10
# Moovup may be blocked on GitHub Actions — don't abort if it fails
python main.py --source moovup --keyword 'graduate' --pages 3 || echo "moovup failed, continuing"
sleep 10
python main.py --source moovup --keyword '畢業生' --pages 3 || echo "moovup failed, continuing"
sleep 10
python main.py --source jobsdb --keyword 'graduate' --pages 3 --detail
sleep 10
python main.py --source jobsdb --keyword '畢業生' --pages 3 --detail
sleep 10
jobradar update
python gba_to_jobs.py
mv gba_jobs.json output/ 2>/dev/null || true
python merge.py
#cp jobs.json /Users/keithtkh/Work/baystart/ios-app-baystart/ios-app-baystart/jobs.json
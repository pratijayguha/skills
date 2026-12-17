#!/usr/bin/env bash
# Run by cron at 02:00. The output is sent as the morning report.
set -eu
cd "$(dirname "$0")/.."
python3 -m fetcher.report "${JOBS_URL:-https://jobs.example.com/today.json}"

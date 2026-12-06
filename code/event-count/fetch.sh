#!/bin/sh
# Download the public inputs for the event count into ./dl (run from this folder's parent work dir).
# AI Layoffs register (live CSV; Zenodo v1.36 is the archived version), SEC ticker list, Layoffs.fyi AI tracker.
set -e
mkdir -p dl
UA="research-data-fetch/1.0"
curl -sL -A "$UA" https://ailayoffs.org/api/register.csv -o dl/live.csv
curl -sL -A "$UA" "https://zenodo.org/api/records/23587412/files/ai-layoffs-register.csv/content" -o dl/reg-ai-layoffs-register.csv
curl -sL -A "$UA" https://www.sec.gov/files/company_tickers_exchange.json -o dl/sec_tickers.json
curl -sL --max-time 120 https://layoffs-fyi.onrender.com/api/ai-layoffs-stats -o dl/lfyi-stats.json

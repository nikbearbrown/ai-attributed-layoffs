# Event count code

Counts AI-attributed layoff events that the paper's main test could use. Results and caveats are in [docs/EVENT-COUNT.md](../../docs/EVENT-COUNT.md).

Run from an empty work folder, in this order:

```bash
sh path/to/fetch.sh                                   # public inputs into ./dl
python3 -I path/to/funnel.py dl/live.csv dl/sec_tickers.json out-events.csv
python3 -I path/to/classify.py                        # fetches SEC filer records into dl/subs, writes out-events-classified.csv
python3 -I path/to/merge.py                           # adds Layoffs.fyi, writes out-merged.json
```

The live register and Layoffs.fyi change daily, so a rerun will not reproduce the 2026-12-05 counts exactly. The SEC requests use a generic User-Agent and pause between calls.

<a href="https://monetizednow.com"><img src="docs/images/logo.png" alt="MonetizedNow" width="96"></a>

# Creator monetization tools and data

Free YouTube and TikTok monetization calculators for JavaScript and Python, plus an open dataset of what YouTube channels and TikTok accounts cost. Made by [MonetizedNow](https://monetizednow.com).

| What | Where |
|---|---|
| JavaScript package | [`js/`](js) · `npm install monetizednow` |
| Python package | [`python/`](python) · `pip install monetizednow` |
| Market price dataset | [`data/`](data) |
| Documentation | [monetizednow.github.io/creator-monetization](https://monetizednow.github.io/creator-monetization/) |

## Try it

```bash
npx monetizednow youtube-check --subscribers 800 --watch-hours 3500
```

## What the data shows

![Median YouTube channel asking price by subscriber count, monetized and not monetized](images/youtube-price-by-monetization.png)

- The median asking price for a YouTube channel was **$89** on November 26, 2026, across 5,475 listings.
- With 1,000 to 9,999 subscribers, sellers who said monetization was on asked a median of **$150**. Those who didn't asked **$49**.
- From February 1, 2027, new YouTube Partner Program applicants need **8,000 watch hours or 20 million Shorts views** for ad revenue, double the current bar.

Asking prices are not sale prices. Read the [method and limits](data/README.md) before you quote a number. Permanent copy: [doi.org/10.5281/zenodo.25302733](https://doi.org/10.5281/zenodo.25302733).

## Develop

```bash
cd js && npm test
cd python && PYTHONPATH=src python -m unittest discover -s tests
```

Both packages run the same cases in `test-cases.json`, so they always agree.

## License

Code: [MIT](LICENSE). Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), free to use with credit. See [CITATION.cff](CITATION.cff).

MonetizedNow sells monetized YouTube channels and TikTok accounts. It is not affiliated with YouTube, Google or TikTok.

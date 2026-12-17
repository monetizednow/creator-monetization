# YouTube and TikTok account market prices, October to December 2026

What sellers ask for YouTube channels and TikTok accounts on public marketplaces, grouped by audience size, plus the official monetization thresholds. Collected by [MonetizedNow](https://monetizednow.com).

## Key findings

- **YouTube channels:** the median asking price was **$89** on November 26, 2026, across 5,475 channels listed on DealBaron. The middle half asked $25 to $215.
- **By size:** the median was $20 under 1,000 subscribers, $120 for 1,000 to 9,999, $129 for 10,000 to 99,999, $450 for 100,000 to 999,999, and $2,100 for 1 million or more.
- **Monetization changes the price:** for channels with 1,000 to 9,999 subscribers, sellers who said monetization was on asked a median of **$150**. Those who didn't asked **$49**.
- **Monetized channels leave faster:** 54.5% of channels marked as monetized on October 29 were no longer listed four weeks later, against 33.3% of the rest.
- **TikTok accounts:** accounts with 10,000 to 49,999 followers had a median asking price of **$80** on DealBaron on November 12, 2026 (283 listings).
- **Few TikTok listings claim to be monetized:** 30 of 724 listings (4.1%) on G2G and Accsmarket on December 10, 2026.

## Charts

![Median YouTube channel asking price by subscriber count](https://monetizednow.github.io/creator-monetization/images/youtube-price-by-size.png)

![Median YouTube channel asking price, monetized and not monetized](https://monetizednow.github.io/creator-monetization/images/youtube-price-by-monetization.png)

![Share of YouTube listings gone after four weeks](https://monetizednow.github.io/creator-monetization/images/youtube-listing-turnover.png)

![Median TikTok account asking price by follower count](https://monetizednow.github.io/creator-monetization/images/tiktok-price-by-size.png)

## Files

| File | What it holds | Rows |
|---|---|---|
| `youtube_asking_price_by_subscribers.csv` | Asking prices on four dates, by subscriber band | 24 |
| `youtube_asking_price_by_monetization.csv` | Asking prices with and without the seller's "monetization enabled" mark | 10 |
| `youtube_listing_turnover_4_weeks.csv` | How many channels were no longer listed after four weeks | 12 |
| `tiktok_asking_price_by_followers.csv` | Asking prices on two dates, by follower band | 12 |
| `tiktok_marketplace_monetized_claims.csv` | Share of listings that claim to be monetized, by marketplace | 9 |
| `platform_monetization_thresholds.csv` | YouTube Partner Program and TikTok Creator Rewards entry requirements | 4 |

## Columns

- `snapshot_date`: the day the listings were counted.
- `subscriber_band`, `follower_band`: audience size as stated on the listing. `1000_9999` means 1,000 to 9,999.
- `listings`: how many listings were counted.
- `price_q1_usd`, `price_median_usd`, `price_q3_usd`: 25th percentile, median and 75th percentile asking price in US dollars.
- `seller_says_monetized`: `yes` if the seller ticked "monetization enabled".
- `no_longer_listed_pct`: share of the starting listings that were gone at the end date.
- `listings_claiming_monetized`: TikTok listings whose text says the account is monetized.

## Method

Public listing pages on DealBaron, G2G, Accsmarket and Z2U were counted on the dates shown. Duplicate listing numbers were removed. Quartiles use Python's `statistics.quantiles(n=4)`. Only totals and medians are published here: no seller names, channel names or links.

## Limits

- These are **asking prices, not sale prices**.
- A listing that disappears may have sold, been withdrawn or been taken down.
- Audience size, income and monetization are the sellers' own statements. They were not checked.
- The TikTok marketplaces counted differ by date, so compare the same marketplace across dates, not the totals. On November 19 one Z2U seller posted 972 listings, which is noted in the file.
- **Our interest:** MonetizedNow sells monetized YouTube channels and TikTok accounts. The data covers other marketplaces, not our own store.

## Free tools and guides

- [YouTube channel worth calculator](https://monetizednow.com/youtube-channel-worth-calculator)
- [TikTok account worth calculator](https://monetizednow.com/tiktok-account-worth-calculator)
- [YouTube monetization checker](https://monetizednow.com/youtube-monetization-checker)
- [TikTok monetization checker](https://monetizednow.com/tiktok-monetization-checker)
- [What YouTube channels sell for, explained](https://monetizednow.com/blog/how-much-do-youtube-channels-sell-for)
- [JavaScript and Python packages](https://github.com/monetizednow/creator-monetization)

## License and citation

Free to use with credit under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

> MonetizedNow (2026). *YouTube and TikTok account market prices, October to December 2026* (version 1.0.0). Zenodo. https://doi.org/10.5281/zenodo.25302733

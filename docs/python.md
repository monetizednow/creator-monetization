# Python package

YouTube and TikTok monetization calculators for Python. Check if a channel can join the YouTube Partner Program or TikTok Creator Rewards, and estimate earnings, engagement rate and watch hours. No dependencies and no network calls.

## Install

```bash
pip install monetizednow
```

## Use it from the command line

```bash
monetizednow youtube-check --subscribers 800 --watch-hours 3500
monetizednow tiktok-check --followers 12000 --views-30-days 150000 --country US
monetizednow youtube-earnings --views 250000 --niche finance
monetizednow tiktok-earnings --views 500000 --qualified-percent 50
monetizednow engagement --followers 10000 --views 2500 --likes 180 --comments 12 --shares 8 --saves 6
monetizednow watch-hours --current-hours 400 --views-per-video 1000 --minutes-per-view 4 --videos-per-week 3
```

## Use it in code

```python
from monetizednow import youtube_eligibility, youtube_earnings, tiktok_eligibility

youtube_eligibility(subscribers=800, watch_hours=3500, date="2026-12-16")["ad_revenue"]
# {'can_apply': False, 'target': {...}, 'missing': {'subscribers': 200, 'watch_hours': 500, 'shorts_views': 10000000}}

youtube_earnings(views=250000, niche="faceless")
# {'low': 375.0, 'high': 1000.0, 'currency': 'USD'}

tiktok_eligibility(followers=10000, views_30_days=100000, country="GB")["can_apply"]
# True
```

| Function | What it answers |
|---|---|
| `youtube_eligibility` | Can this channel apply to the YouTube Partner Program, and what is missing? |
| `tiktok_eligibility` | Can this account apply to TikTok Creator Rewards? |
| `youtube_earnings` | What could these YouTube views earn from ads? |
| `tiktok_earnings` | What could these TikTok views earn from Creator Rewards? |
| `engagement_rate` | Is this engagement rate good for the account's size? |
| `watch_hours_forecast` | When will this channel reach 4,000 or 8,000 watch hours? |

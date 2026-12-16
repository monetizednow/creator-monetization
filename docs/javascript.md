# JavaScript package

YouTube and TikTok monetization calculators for JavaScript. Check if a channel can join the YouTube Partner Program or TikTok Creator Rewards, and estimate earnings, engagement rate and watch hours. No dependencies and no network calls.

## Install

```bash
npm install monetizednow
```

## Use it from the command line

```bash
npx monetizednow youtube-check --subscribers 800 --watch-hours 3500
npx monetizednow tiktok-check --followers 12000 --views-30-days 150000 --country US
npx monetizednow youtube-earnings --views 250000 --niche finance
npx monetizednow tiktok-earnings --views 500000 --qualified-percent 50
npx monetizednow engagement --followers 10000 --views 2500 --likes 180 --comments 12 --shares 8 --saves 6
npx monetizednow watch-hours --current-hours 400 --views-per-video 1000 --minutes-per-view 4 --videos-per-week 3
```

## Use it in code

```js
import { youtubeEligibility, youtubeEarnings, tiktokEligibility } from 'monetizednow';

youtubeEligibility({ subscribers: 800, watchHours: 3500, date: '2026-12-16' }).adRevenue;
// { canApply: false, target: {...}, missing: { subscribers: 200, watchHours: 500, shortsViews: 10000000 } }

youtubeEarnings({ views: 250000, niche: 'faceless' });
// { low: 375, high: 1000, currency: 'USD' }

tiktokEligibility({ followers: 10000, views30Days: 100000, country: 'GB' }).canApply;
// true
```

| Function | What it answers |
|---|---|
| `youtubeEligibility` | Can this channel apply to the YouTube Partner Program, and what is missing? |
| `tiktokEligibility` | Can this account apply to TikTok Creator Rewards? |
| `youtubeEarnings` | What could these YouTube views earn from ads? |
| `tiktokEarnings` | What could these TikTok views earn from Creator Rewards? |
| `engagementRate` | Is this engagement rate good for the account's size? |
| `watchHoursForecast` | When will this channel reach 4,000 or 8,000 watch hours? |

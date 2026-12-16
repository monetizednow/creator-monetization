// Creator monetization calculators for YouTube and TikTok. No dependencies, no network calls.
// Thresholds come from YouTube and TikTok help pages. Earnings figures are estimates, never promises.

export const YPP_CHANGE_DATE = '2027-02-01';
export const YOUTUBE_FAN_FUNDING = Object.freeze({ subscribers: 500, watchHours: 3000, shortsViews: 3_000_000 });
export const YOUTUBE_ADS_CURRENT = Object.freeze({ subscribers: 1000, watchHours: 4000, shortsViews: 10_000_000 });
export const YOUTUBE_ADS_FROM_2027 = Object.freeze({ subscribers: 1000, watchHours: 8000, shortsViews: 20_000_000 });
export const TIKTOK_REWARDS = Object.freeze({ followers: 10_000, views30Days: 100_000 });
export const TIKTOK_REWARDS_COUNTRIES = Object.freeze(['US', 'GB', 'DE', 'FR', 'JP', 'KR', 'BR', 'MX']);

// Creator-reported range for US audiences, USD per 1,000 qualified views. TikTok publishes no rate.
export const TIKTOK_US_RPM = Object.freeze({ low: 0.4, high: 1.0 });
// Illustrative long-form bands inside the $1 to $10 range creators report. YouTube publishes no rate by niche.
export const YOUTUBE_LONG_RPM = Object.freeze({
  finance: [6, 10], tech: [4.5, 9], education: [3.5, 7], health: [3, 6.5], home: [2.5, 6], beauty: [2, 5],
  food: [1.8, 4.5], faceless: [1.5, 4], entertainment: [1.2, 3.5], gaming: [1, 3], kids: [1, 2.5],
});
export const YOUTUBE_SHORTS_RPM = Object.freeze([0.03, 0.1]);
const MIXED_AUDIENCE = 0.35;
// Socialinsider TikTok benchmarks: engagement rate by views, percent.
const ENGAGEMENT_BENCHMARKS = [[5000, 4.4], [10_000, 4.0], [50_000, 3.9], [100_000, 3.75], [Infinity, 3.95]];
const DAY = 86_400_000;

const num = (value, name) => {
  const n = value === undefined ? 0 : Number(value);
  if (!Number.isFinite(n) || n < 0) throw new RangeError(`${name} must be a number of 0 or more`);
  return n;
};
const cents = (n) => Math.round((n + Number.EPSILON) * 100) / 100;
const day = (value) => {
  const d = value === undefined ? new Date() : new Date(value);
  if (Number.isNaN(d.getTime())) throw new RangeError('date must be a valid date, such as 2027-02-01');
  return d.toISOString().slice(0, 10);
};

function tier(m, t) {
  const missing = {
    subscribers: Math.max(0, t.subscribers - m.subscribers),
    watchHours: Math.max(0, t.watchHours - m.watchHours),
    shortsViews: Math.max(0, t.shortsViews - m.shortsViews),
  };
  return {
    canApply: missing.subscribers === 0 && (missing.watchHours === 0 || missing.shortsViews === 0),
    target: { ...t },
    missing,
  };
}

/** Check a channel against both YouTube Partner Program tiers on a given date. Watch hours OR Shorts views count. */
export function youtubeEligibility({ subscribers, watchHours, shortsViews, date } = {}) {
  const m = { subscribers: num(subscribers, 'subscribers'), watchHours: num(watchHours, 'watchHours'), shortsViews: num(shortsViews, 'shortsViews') };
  const on = day(date);
  return { date: on, fanFunding: tier(m, YOUTUBE_FAN_FUNDING), adRevenue: tier(m, on < YPP_CHANGE_DATE ? YOUTUBE_ADS_CURRENT : YOUTUBE_ADS_FROM_2027) };
}

/** Check an account against the TikTok Creator Rewards follower, view and country rules. */
export function tiktokEligibility({ followers, views30Days, country = 'US' } = {}) {
  const code = String(country).toUpperCase();
  const missing = {
    followers: Math.max(0, TIKTOK_REWARDS.followers - num(followers, 'followers')),
    views30Days: Math.max(0, TIKTOK_REWARDS.views30Days - num(views30Days, 'views30Days')),
  };
  const countryEligible = TIKTOK_REWARDS_COUNTRIES.includes(code);
  return { canApply: countryEligible && missing.followers === 0 && missing.views30Days === 0, countryEligible, target: { ...TIKTOK_REWARDS }, missing };
}

/** Estimate YouTube ad revenue for a number of views. */
export function youtubeEarnings({ views, niche = 'faceless', format = 'long', topMarketAudience = true } = {}) {
  if (!Object.hasOwn(YOUTUBE_LONG_RPM, niche)) throw new RangeError(`niche must be one of: ${Object.keys(YOUTUBE_LONG_RPM).join(', ')}`);
  if (format !== 'long' && format !== 'shorts') throw new RangeError('format must be "long" or "shorts"');
  const factor = topMarketAudience ? 1 : MIXED_AUDIENCE;
  const [low, high] = (format === 'shorts' ? YOUTUBE_SHORTS_RPM : YOUTUBE_LONG_RPM[niche]).map((r) => r * factor);
  const k = num(views, 'views') / 1000;
  return { low: cents(k * low), high: cents(k * high), currency: 'USD' };
}

/** Estimate TikTok Creator Rewards from US viewers. qualifiedPercent is the share of views that qualify. */
export function tiktokEarnings({ views, qualifiedPercent = 50 } = {}) {
  const qualified = num(views, 'views') * (Math.min(100, num(qualifiedPercent, 'qualifiedPercent')) / 100);
  return { qualifiedViews: Math.round(qualified), low: cents((qualified / 1000) * TIKTOK_US_RPM.low), high: cents((qualified / 1000) * TIKTOK_US_RPM.high), currency: 'USD' };
}

/** TikTok engagement rate by views and by followers, in percent, with the benchmark for the account size. */
export function engagementRate({ followers, views, likes, comments, shares, saves } = {}) {
  const f = num(followers, 'followers');
  const v = num(views, 'views');
  const total = num(likes, 'likes') + num(comments, 'comments') + num(shares, 'shares') + num(saves, 'saves');
  return {
    interactions: total,
    byViews: v ? cents((total / v) * 100) : null,
    byFollowers: f ? cents((total / f) * 100) : null,
    benchmarkByViews: ENGAGEMENT_BENCHMARKS.find(([max]) => f < max)[1],
  };
}

/** Weeks until a channel reaches a watch-hour target. null means the pace is too slow for the rolling 12-month window. */
export function watchHoursForecast({ currentHours, viewsPerVideo, minutesPerView, videosPerWeek, target = 4000, date } = {}) {
  const held = num(currentHours, 'currentHours');
  const goal = num(target, 'target');
  const weekly = (num(videosPerWeek, 'videosPerWeek') * num(viewsPerVideo, 'viewsPerVideo') * num(minutesPerView, 'minutesPerView')) / 60;
  const start = day(date);
  let weeks = null;
  if (held >= goal) weeks = 0;
  else if (weekly > 0 && weekly * 52 >= goal) weeks = Math.ceil((goal - held) / weekly);
  return {
    weeklyHours: cents(weekly),
    weeks,
    reachedOn: weeks === null ? null : new Date(Date.parse(start) + weeks * 7 * DAY).toISOString().slice(0, 10),
  };
}

"""Creator monetization calculators for YouTube and TikTok. No dependencies, no network calls.

Thresholds come from YouTube and TikTok help pages. Earnings figures are estimates, never promises.
"""
from __future__ import annotations

import math
from datetime import date as _date, timedelta
from typing import Optional, Union

__version__ = "1.0.0"
__all__ = [
    "youtube_eligibility", "tiktok_eligibility", "youtube_earnings",
    "tiktok_earnings", "engagement_rate", "watch_hours_forecast",
]

YPP_CHANGE_DATE = _date(2027, 2, 1)
YOUTUBE_FAN_FUNDING = {"subscribers": 500, "watch_hours": 3000, "shorts_views": 3_000_000}
YOUTUBE_ADS_CURRENT = {"subscribers": 1000, "watch_hours": 4000, "shorts_views": 10_000_000}
YOUTUBE_ADS_FROM_2027 = {"subscribers": 1000, "watch_hours": 8000, "shorts_views": 20_000_000}
TIKTOK_REWARDS = {"followers": 10_000, "views_30_days": 100_000}
TIKTOK_REWARDS_COUNTRIES = ("US", "GB", "DE", "FR", "JP", "KR", "BR", "MX")

# Creator-reported range for US audiences, USD per 1,000 qualified views. TikTok publishes no rate.
TIKTOK_US_RPM = (0.4, 1.0)
# Illustrative long-form bands inside the $1 to $10 range creators report. YouTube publishes no rate by niche.
YOUTUBE_LONG_RPM = {
    "finance": (6, 10), "tech": (4.5, 9), "education": (3.5, 7), "health": (3, 6.5), "home": (2.5, 6),
    "beauty": (2, 5), "food": (1.8, 4.5), "faceless": (1.5, 4), "entertainment": (1.2, 3.5),
    "gaming": (1, 3), "kids": (1, 2.5),
}
YOUTUBE_SHORTS_RPM = (0.03, 0.1)
_MIXED_AUDIENCE = 0.35
# Socialinsider TikTok benchmarks: engagement rate by views, percent.
_ENGAGEMENT_BENCHMARKS = ((5000, 4.4), (10_000, 4.0), (50_000, 3.9), (100_000, 3.75), (math.inf, 3.95))

DateLike = Union[str, _date, None]


def _num(value: float, name: str) -> float:
    n = float(value)
    if not math.isfinite(n) or n < 0:
        raise ValueError(f"{name} must be a number of 0 or more")
    return int(n) if n.is_integer() else n


def _cents(n: float) -> float:
    return math.floor((n + 2.220446049250313e-16) * 100 + 0.5) / 100


def _day(value: DateLike) -> _date:
    if value is None:
        return _date.today()
    return _date.fromisoformat(value) if isinstance(value, str) else value


def _tier(have: dict, target: dict) -> dict:
    missing = {k: max(0, target[k] - have[k]) for k in target}
    can_apply = missing["subscribers"] == 0 and (missing["watch_hours"] == 0 or missing["shorts_views"] == 0)
    return {"can_apply": can_apply, "target": dict(target), "missing": missing}


def youtube_eligibility(subscribers: float = 0, watch_hours: float = 0, shorts_views: float = 0, date: DateLike = None) -> dict:
    """Check a channel against both YouTube Partner Program tiers on a given date. Watch hours OR Shorts views count."""
    have = {"subscribers": _num(subscribers, "subscribers"), "watch_hours": _num(watch_hours, "watch_hours"),
            "shorts_views": _num(shorts_views, "shorts_views")}
    on = _day(date)
    ads = YOUTUBE_ADS_CURRENT if on < YPP_CHANGE_DATE else YOUTUBE_ADS_FROM_2027
    return {"date": on.isoformat(), "fan_funding": _tier(have, YOUTUBE_FAN_FUNDING), "ad_revenue": _tier(have, ads)}


def tiktok_eligibility(followers: float = 0, views_30_days: float = 0, country: str = "US") -> dict:
    """Check an account against the TikTok Creator Rewards follower, view and country rules."""
    missing = {"followers": max(0, TIKTOK_REWARDS["followers"] - _num(followers, "followers")),
               "views_30_days": max(0, TIKTOK_REWARDS["views_30_days"] - _num(views_30_days, "views_30_days"))}
    eligible = country.upper() in TIKTOK_REWARDS_COUNTRIES
    return {"can_apply": eligible and not any(missing.values()), "country_eligible": eligible,
            "target": dict(TIKTOK_REWARDS), "missing": missing}


def youtube_earnings(views: float = 0, niche: str = "faceless", format: str = "long", top_market_audience: bool = True) -> dict:
    """Estimate YouTube ad revenue for a number of views."""
    if niche not in YOUTUBE_LONG_RPM:
        raise ValueError("niche must be one of: " + ", ".join(YOUTUBE_LONG_RPM))
    if format not in ("long", "shorts"):
        raise ValueError('format must be "long" or "shorts"')
    factor = 1 if top_market_audience else _MIXED_AUDIENCE
    low, high = YOUTUBE_SHORTS_RPM if format == "shorts" else YOUTUBE_LONG_RPM[niche]
    k = _num(views, "views") / 1000
    return {"low": _cents(k * (low * factor)), "high": _cents(k * (high * factor)), "currency": "USD"}


def tiktok_earnings(views: float = 0, qualified_percent: float = 50) -> dict:
    """Estimate TikTok Creator Rewards from US viewers. qualified_percent is the share of views that qualify."""
    qualified = _num(views, "views") * (min(100, _num(qualified_percent, "qualified_percent")) / 100)
    return {"qualified_views": math.floor(qualified + 0.5), "low": _cents(qualified / 1000 * TIKTOK_US_RPM[0]),
            "high": _cents(qualified / 1000 * TIKTOK_US_RPM[1]), "currency": "USD"}


def engagement_rate(followers: float = 0, views: float = 0, likes: float = 0, comments: float = 0, shares: float = 0, saves: float = 0) -> dict:
    """TikTok engagement rate by views and by followers, in percent, with the benchmark for the account size."""
    f, v = _num(followers, "followers"), _num(views, "views")
    total = _num(likes, "likes") + _num(comments, "comments") + _num(shares, "shares") + _num(saves, "saves")
    return {"interactions": total, "by_views": _cents(total / v * 100) if v else None,
            "by_followers": _cents(total / f * 100) if f else None,
            "benchmark_by_views": next(rate for limit, rate in _ENGAGEMENT_BENCHMARKS if f < limit)}


def watch_hours_forecast(current_hours: float = 0, views_per_video: float = 0, minutes_per_view: float = 0,
                         videos_per_week: float = 0, target: float = 4000, date: DateLike = None) -> dict:
    """Weeks until a channel reaches a watch-hour target. None means the pace is too slow for the rolling 12-month window."""
    held, goal = _num(current_hours, "current_hours"), _num(target, "target")
    weekly = _num(videos_per_week, "videos_per_week") * _num(views_per_video, "views_per_video") * _num(minutes_per_view, "minutes_per_view") / 60
    weeks: Optional[int] = None
    if held >= goal:
        weeks = 0
    elif weekly > 0 and weekly * 52 >= goal:
        weeks = math.ceil((goal - held) / weekly)
    reached = None if weeks is None else (_day(date) + timedelta(weeks=weeks)).isoformat()
    return {"weekly_hours": _cents(weekly), "weeks": weeks, "reached_on": reached}

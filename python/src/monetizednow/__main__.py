"""Command line for the calculators: python -m monetizednow youtube-check --subscribers 800 --watch-hours 3500"""
import argparse
import json
import sys

from . import (__version__, engagement_rate, tiktok_earnings, tiktok_eligibility, watch_hours_forecast,
               youtube_earnings, youtube_eligibility)

COMMANDS = {
    "youtube-check": (youtube_eligibility, {"subscribers": float, "watch_hours": float, "shorts_views": float, "date": str}),
    "tiktok-check": (tiktok_eligibility, {"followers": float, "views_30_days": float, "country": str}),
    "youtube-earnings": (youtube_earnings, {"views": float, "niche": str, "format": str}),
    "tiktok-earnings": (tiktok_earnings, {"views": float, "qualified_percent": float}),
    "engagement": (engagement_rate, dict.fromkeys(("followers", "views", "likes", "comments", "shares", "saves"), float)),
    "watch-hours": (watch_hours_forecast, {"current_hours": float, "views_per_video": float, "minutes_per_view": float,
                                           "videos_per_week": float, "target": float, "date": str}),
}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="monetizednow", description="Creator monetization calculators for YouTube and TikTok")
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name, (fn, options) in COMMANDS.items():
        p = sub.add_parser(name, help=fn.__doc__, description=fn.__doc__)
        for option, kind in options.items():
            p.add_argument("--" + option.replace("_", "-"), type=kind, default=argparse.SUPPRESS)
        if name == "youtube-earnings":
            p.add_argument("--mixed-audience", dest="top_market_audience", action="store_false", default=True)
    args = vars(parser.parse_args(argv))
    fn = COMMANDS[args.pop("command")][0]
    try:
        print(json.dumps(fn(**args), indent=2))
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""
Weekly Tech Projects Report
Runs every Sunday at 17:30 Paris time.
Collects data from Google Search Console, MongoDB, and Vercel,
then outputs a formatted Telegram-friendly report.

Usage:
  python3 weekly-report.py          # print report to stdout
  python3 weekly-report.py --json   # output raw JSON
"""

import sys
import os
import json
from datetime import datetime

# Add parent dir to path for lib imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from lib.gsc import fetch_gsc_report
from lib.mongo import fetch_mongo_report
from lib.vercel import fetch_vercel_report


def format_report(gsc, mongo, vercel):
    """Format all data into a Telegram-friendly message."""
    lines = []
    now = datetime.now().strftime("%A %B %d, %Y")
    lines.append(f"👑 **Weekly Tech Report — {now}**\n")

    # --- Google Search Console ---
    lines.append("📊 **Google Search Console** (last 7 days)")
    for site, data in gsc.items():
        if "error" in data:
            lines.append(f"  ❌ {site}: {data['error']}")
            continue
        t = data["totals"]
        tr = data["trends"]
        lines.append(f"\n  🌐 **{site}**")
        lines.append(f"  Clicks: {t['clicks']} ({tr['clicks']}) · Impressions: {t['impressions']} ({tr['impressions']})")
        lines.append(f"  CTR: {t['ctr']}% · Avg Position: {t['position']}")

        if data.get("top_queries"):
            lines.append("  Top queries:")
            for q in data["top_queries"][:3]:
                lines.append(f"    • \"{q['query']}\" — {q['clicks']} clicks, pos {q['position']}")

        if data.get("top_pages"):
            lines.append("  Top pages:")
            for p in data["top_pages"][:3]:
                lines.append(f"    • {p['page'] or '/'} — {p['clicks']} clicks")

    # --- MongoDB ---
    lines.append("\n💾 **MongoDB**")

    if "benchmarked" in mongo:
        d = mongo["benchmarked"]
        if "error" in d:
            lines.append(f"  ❌ CyberMBA: {d['error']}")
        else:
            lines.append(f"\n  🎓 **CyberMBA (Benchmarked)**")
            lines.append(f"  Users: {d['total_users']} (new: {d['new_users_7d']})")
            lines.append(f"  Certifications: {d['total_certifications']}")
            lines.append(f"  Test results: {d['total_test_results']} (new: {d['new_test_results_7d']})")
            lines.append(f"  Partner companies: {d['total_partner_companies']}")

    if "teamdesk" in mongo:
        d = mongo["teamdesk"]
        if "error" in d:
            lines.append(f"  ❌ TeamDesk: {d['error']}")
        else:
            lines.append(f"\n  📋 **TeamDesk**")
            lines.append(f"  Users: {d['total_users']} (new: {d['new_users_7d']})")
            lines.append(f"  Organizations: {d['total_organizations']} (new: {d['new_organizations_7d']})")
            lines.append(f"  Projects: {d['total_projects']} (new: {d['new_projects_7d']})")
            lines.append(f"  Consultants: {d['total_consultants']}")

    # --- Vercel ---
    lines.append("\n🚀 **Vercel Deployments** (last 7 days)")
    for project, data in vercel.items():
        if "error" in data:
            lines.append(f"  ❌ {project}: {data['error']}")
            continue
        status_emoji = "✅" if data["failed"] == 0 else "⚠️"
        lines.append(f"  {status_emoji} **{project}**: {data['deployments_7d']} deploys ({data['successful']} ok, {data['failed']} failed)")
        if data.get("latest"):
            lines.append(f"    Latest: {data['latest']['created']} ({data['latest']['state']})")

    # --- Summary ---
    lines.append("\n---")
    lines.append("That's the overview. Anything you want me to dig into or any improvements to suggest? Tag a Trello card with Clovis and I'll handle it. 👑")

    return "\n".join(lines)


def main():
    raw_mode = "--json" in sys.argv

    print("Fetching Google Search Console data...", file=sys.stderr)
    gsc = fetch_gsc_report()

    print("Fetching MongoDB data...", file=sys.stderr)
    mongo = fetch_mongo_report()

    print("Fetching Vercel data...", file=sys.stderr)
    vercel = fetch_vercel_report()

    if raw_mode:
        print(json.dumps({"gsc": gsc, "mongo": mongo, "vercel": vercel}, indent=2, default=str))
    else:
        report = format_report(gsc, mongo, vercel)
        print(report)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Weekly Garmin Health Report
Pulls 7 days of data from Garmin Connect, formats a comprehensive report.
Run every Sunday at 18:00 Paris time.

Usage:
  python3 garmin-report.py           # formatted report
  python3 garmin-report.py --json    # raw JSON
"""

import json
import sys
from datetime import date, timedelta
from garminconnect import Garmin

CREDS_PATH = "/home/asaussier/.openclaw/credentials/garmin.json"


def load_client():
    with open(CREDS_PATH) as f:
        creds = json.load(f)
    client = Garmin(creds["email"], creds["password"])
    client.login()
    return client


def fetch_weekly_data(client):
    today = date.today()
    week_ago = today - timedelta(days=7)
    
    report = {
        "period": f"{week_ago} to {today}",
        "daily": [],
        "activities": [],
        "sleep_avg": {},
        "hr_avg": {},
    }
    
    total_steps = 0
    total_calories = 0
    total_active_mins = 0
    total_stress = 0
    total_sleep_secs = 0
    total_deep = 0
    total_light = 0
    total_rem = 0
    total_rest_hr = 0
    sleep_days = 0
    hr_days = 0
    stress_days = 0
    bb_highs = []
    bb_lows = []
    
    for i in range(7):
        d = today - timedelta(days=i+1)  # yesterday back to 7 days ago
        ds = d.isoformat()
        
        try:
            stats = client.get_stats(ds)
            steps = stats.get("totalSteps", 0) or 0
            cals = stats.get("totalKilocalories", 0) or 0
            active = (stats.get("activeSeconds", 0) or 0) // 60
            stress = stats.get("averageStressLevel", 0) or 0
            rest_hr = stats.get("restingHeartRate", 0) or 0
            bb_high = stats.get("bodyBatteryHighestValue", 0) or 0
            bb_low = stats.get("bodyBatteryLowestValue", 0) or 0
            
            total_steps += steps
            total_calories += cals
            total_active_mins += active
            if stress > 0:
                total_stress += stress
                stress_days += 1
            if rest_hr > 0:
                total_rest_hr += rest_hr
                hr_days += 1
            if bb_high > 0:
                bb_highs.append(bb_high)
                bb_lows.append(bb_low)
            
            day_data = {
                "date": ds,
                "steps": steps,
                "calories": round(cals),
                "active_mins": active,
                "rest_hr": rest_hr,
                "stress": stress,
                "body_battery": f"{bb_high}/{bb_low}",
            }
            
            # Sleep
            try:
                sleep = client.get_sleep_data(ds)
                sl = sleep.get("dailySleepDTO", {})
                sleep_secs = sl.get("sleepTimeSeconds", 0) or 0
                deep = sl.get("deepSleepSeconds", 0) or 0
                light = sl.get("lightSleepSeconds", 0) or 0
                rem = sl.get("remSleepSeconds", 0) or 0
                
                day_data["sleep_hours"] = round(sleep_secs / 3600, 1)
                day_data["deep_min"] = deep // 60
                day_data["rem_min"] = rem // 60
                
                if sleep_secs > 0:
                    total_sleep_secs += sleep_secs
                    total_deep += deep
                    total_light += light
                    total_rem += rem
                    sleep_days += 1
            except:
                day_data["sleep_hours"] = "N/A"
            
            report["daily"].append(day_data)
        except Exception as e:
            report["daily"].append({"date": ds, "error": str(e)})
    
    # Activities
    try:
        activities = client.get_activities(0, 20)
        for a in activities:
            adate = a.get("startTimeLocal", "")[:10]
            if adate >= str(week_ago):
                report["activities"].append({
                    "date": adate,
                    "name": a.get("activityName", "Unknown"),
                    "distance_km": round((a.get("distance", 0) or 0) / 1000, 1),
                    "duration_min": round((a.get("duration", 0) or 0) / 60),
                    "avg_hr": a.get("averageHR"),
                    "max_hr": a.get("maxHeartRate"),
                    "calories": a.get("calories"),
                })
    except:
        pass
    
    # Averages
    report["averages"] = {
        "daily_steps": round(total_steps / 7),
        "daily_calories": round(total_calories / 7),
        "daily_active_mins": round(total_active_mins / 7),
        "avg_stress": round(total_stress / stress_days) if stress_days else 0,
        "avg_rest_hr": round(total_rest_hr / hr_days) if hr_days else 0,
        "avg_sleep_hours": round(total_sleep_secs / sleep_days / 3600, 1) if sleep_days else 0,
        "avg_deep_min": round(total_deep / sleep_days / 60) if sleep_days else 0,
        "avg_rem_min": round(total_rem / sleep_days / 60) if sleep_days else 0,
        "avg_bb_high": round(sum(bb_highs) / len(bb_highs)) if bb_highs else 0,
        "avg_bb_low": round(sum(bb_lows) / len(bb_lows)) if bb_lows else 0,
        "total_activities": len(report["activities"]),
    }
    
    return report


def format_report(data):
    lines = []
    lines.append(f"⌚ **Garmin Weekly Health Report**")
    lines.append(f"📅 {data['period']}\n")
    
    a = data["averages"]
    
    lines.append("📊 **Weekly Averages**")
    lines.append(f"  👟 Steps: {a['daily_steps']:,}/day")
    lines.append(f"  🔥 Calories: {a['daily_calories']:,}/day")
    lines.append(f"  ⏱ Active: {a['daily_active_mins']}min/day")
    lines.append(f"  ❤️ Resting HR: {a['avg_rest_hr']} bpm")
    lines.append(f"  😰 Stress: {a['avg_stress']}/100")
    lines.append(f"  🔋 Body Battery: {a['avg_bb_high']}↑ / {a['avg_bb_low']}↓")
    
    lines.append(f"\n😴 **Sleep**")
    lines.append(f"  Average: {a['avg_sleep_hours']}h/night")
    lines.append(f"  Deep: {a['avg_deep_min']}min · REM: {a['avg_rem_min']}min")
    
    if data["activities"]:
        lines.append(f"\n🏃 **Activities ({a['total_activities']} this week)**")
        for act in data["activities"]:
            hr_info = f" | ❤️ {act['avg_hr']}/{act['max_hr']}" if act.get("avg_hr") else ""
            lines.append(f"  • {act['date']}: {act['name']} — {act['distance_km']}km, {act['duration_min']}min{hr_info}")
    else:
        lines.append(f"\n🏃 **No recorded activities this week**")
    
    lines.append(f"\n📋 **Daily Breakdown**")
    for d in data["daily"]:
        if "error" in d:
            lines.append(f"  {d['date']}: ❌ error")
            continue
        sleep_str = f"{d['sleep_hours']}h" if d['sleep_hours'] != "N/A" else "N/A"
        lines.append(f"  {d['date']}: {d['steps']:,} steps · {d['rest_hr']}bpm · {sleep_str} sleep · BB {d['body_battery']}")
    
    return "\n".join(lines)


def main():
    raw = "--json" in sys.argv
    
    print("Connecting to Garmin...", file=sys.stderr)
    client = load_client()
    
    print("Fetching 7 days of data...", file=sys.stderr)
    data = fetch_weekly_data(client)
    
    if raw:
        print(json.dumps(data, indent=2, default=str))
    else:
        print(format_report(data))


if __name__ == "__main__":
    main()

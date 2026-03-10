"""
Google Search Console data fetcher.
Pulls last 7 days of search analytics for each verified property.
Returns: clicks, impressions, CTR, avg position + top queries + top pages.
Also compares with previous 7 days to show trends.
"""

import json
import urllib.request
import urllib.parse
from datetime import datetime, timedelta

CREDS_PATH = "/home/asaussier/.openclaw/credentials/google-token.json"

SITES = [
    "sc-domain:nervousmarlin.com",
    "sc-domain:etudes-canada.com",
    "sc-domain:brightbots.io",
]


def _load_token():
    with open(CREDS_PATH) as f:
        creds = json.load(f)
    return creds


def _refresh_token(creds):
    data = urllib.parse.urlencode({
        "client_id": creds["client_id"],
        "client_secret": creds["client_secret"],
        "refresh_token": creds["refresh_token"],
        "grant_type": "refresh_token",
    }).encode()
    req = urllib.request.Request(creds["token_uri"], data=data)
    resp = urllib.request.urlopen(req)
    result = json.loads(resp.read())
    creds["token"] = result["access_token"]
    with open(CREDS_PATH, "w") as f:
        json.dump(creds, f, indent=2)
    return creds["token"]


def _api_call(url, token, data=None):
    """Make a GSC API call, auto-refresh token on 401."""
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data else None, headers=headers)
    try:
        resp = urllib.request.urlopen(req)
        return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        if e.code == 401:
            creds = _load_token()
            new_token = _refresh_token(creds)
            headers["Authorization"] = f"Bearer {new_token}"
            req = urllib.request.Request(url, data=json.dumps(data).encode() if data else None, headers=headers)
            resp = urllib.request.urlopen(req)
            return json.loads(resp.read())
        raise


def _query_analytics(site_url, token, start_date, end_date, dimensions=None, row_limit=10):
    """Query Search Analytics for a site."""
    api_url = f"https://www.googleapis.com/webmasters/v3/sites/{urllib.parse.quote(site_url, safe='')}/searchAnalytics/query"
    body = {
        "startDate": start_date,
        "endDate": end_date,
        "rowLimit": row_limit,
    }
    if dimensions:
        body["dimensions"] = dimensions
    return _api_call(api_url, token, body)


def fetch_gsc_report():
    """Fetch GSC data for all sites. Returns a dict per site with totals, trends, top queries, top pages."""
    creds = _load_token()
    token = creds["token"]

    # Try refreshing token proactively
    try:
        token = _refresh_token(creds)
    except Exception:
        pass

    today = datetime.utcnow().date()
    # GSC data has ~3 day delay
    end = today - timedelta(days=3)
    start = end - timedelta(days=6)  # 7 days
    prev_end = start - timedelta(days=1)
    prev_start = prev_end - timedelta(days=6)

    results = {}
    for site in SITES:
        site_name = site.replace("sc-domain:", "")
        try:
            # Current period totals
            current = _query_analytics(site, token, str(start), str(end))
            prev = _query_analytics(site, token, str(prev_start), str(prev_end))

            # Top queries
            top_queries = _query_analytics(site, token, str(start), str(end), ["query"], 10)
            # Top pages
            top_pages = _query_analytics(site, token, str(start), str(end), ["page"], 10)

            def extract_totals(data):
                rows = data.get("rows", [])
                if not rows:
                    return {"clicks": 0, "impressions": 0, "ctr": 0, "position": 0}
                total_clicks = sum(r.get("clicks", 0) for r in rows)
                total_impressions = sum(r.get("impressions", 0) for r in rows)
                avg_ctr = total_clicks / total_impressions if total_impressions > 0 else 0
                avg_pos = sum(r.get("position", 0) for r in rows) / len(rows) if rows else 0
                return {"clicks": total_clicks, "impressions": total_impressions, "ctr": round(avg_ctr * 100, 1), "position": round(avg_pos, 1)}

            cur_totals = extract_totals(current)
            prev_totals = extract_totals(prev)

            def delta(cur, prev):
                if prev == 0:
                    return "+∞" if cur > 0 else "0"
                pct = ((cur - prev) / prev) * 100
                return f"+{pct:.0f}%" if pct >= 0 else f"{pct:.0f}%"

            results[site_name] = {
                "period": f"{start} to {end}",
                "totals": cur_totals,
                "trends": {
                    "clicks": delta(cur_totals["clicks"], prev_totals["clicks"]),
                    "impressions": delta(cur_totals["impressions"], prev_totals["impressions"]),
                },
                "top_queries": [
                    {"query": r["keys"][0], "clicks": r.get("clicks", 0), "impressions": r.get("impressions", 0), "position": round(r.get("position", 0), 1)}
                    for r in top_queries.get("rows", [])[:5]
                ],
                "top_pages": [
                    {"page": r["keys"][0].replace(f"https://{site_name}", ""), "clicks": r.get("clicks", 0), "impressions": r.get("impressions", 0)}
                    for r in top_pages.get("rows", [])[:5]
                ],
            }
        except Exception as e:
            results[site_name] = {"error": str(e)}

    return results


if __name__ == "__main__":
    report = fetch_gsc_report()
    print(json.dumps(report, indent=2))

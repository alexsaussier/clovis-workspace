"""
Vercel data fetcher for weekly report.
Checks deployments, errors, and usage for each project.
"""

import json
import os
import urllib.request
from datetime import datetime, timedelta

PROJECTS = [
    "etudes-canada",
    "nervous-marlin-website",
    "team-desk",
    "automation-agency",       # brightbots.io
    "benchmarked-learning",    # cybermba
]

PROJECT_DISPLAY = {
    "etudes-canada": "Etudes Canada",
    "nervous-marlin-website": "Nervous Marlin",
    "team-desk": "TeamDesk",
    "automation-agency": "BrightBots",
    "benchmarked-learning": "CyberMBA",
}


def _get_token():
    token = os.environ.get("VERCEL_TOKEN")
    if not token:
        # Try loading from profile
        import subprocess
        result = subprocess.run(["bash", "-c", "source ~/.profile && echo $VERCEL_TOKEN"], capture_output=True, text=True)
        token = result.stdout.strip()
    return token


def _api_call(path, token):
    url = f"https://api.vercel.com{path}"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    resp = urllib.request.urlopen(req)
    return json.loads(resp.read())


def fetch_vercel_report():
    token = _get_token()
    if not token:
        return {"error": "No VERCEL_TOKEN found"}

    results = {}
    since = int((datetime.utcnow() - timedelta(days=7)).timestamp() * 1000)

    for project in PROJECTS:
        display = PROJECT_DISPLAY.get(project, project)
        try:
            # Recent deployments
            deps = _api_call(f"/v6/deployments?projectId={project}&since={since}&limit=20", token)
            deployments = deps.get("deployments", [])

            total_deploys = len(deployments)
            failed = [d for d in deployments if d.get("state") == "ERROR"]
            ready = [d for d in deployments if d.get("state") == "READY"]

            # Latest deployment info
            latest = deployments[0] if deployments else None
            latest_info = None
            if latest:
                created = datetime.fromtimestamp(latest["created"] / 1000)
                latest_info = {
                    "state": latest.get("state", "unknown"),
                    "created": created.strftime("%Y-%m-%d %H:%M"),
                    "url": latest.get("url", ""),
                }

            results[display] = {
                "deployments_7d": total_deploys,
                "successful": len(ready),
                "failed": len(failed),
                "latest": latest_info,
            }
        except urllib.error.HTTPError as e:
            # Try by project name lookup
            try:
                proj_data = _api_call(f"/v9/projects/{project}", token)
                proj_id = proj_data.get("id")
                if proj_id:
                    deps = _api_call(f"/v6/deployments?projectId={proj_id}&since={since}&limit=20", token)
                    deployments = deps.get("deployments", [])
                    total_deploys = len(deployments)
                    failed = [d for d in deployments if d.get("state") == "ERROR"]
                    ready = [d for d in deployments if d.get("state") == "READY"]
                    latest = deployments[0] if deployments else None
                    latest_info = None
                    if latest:
                        created = datetime.fromtimestamp(latest["created"] / 1000)
                        latest_info = {
                            "state": latest.get("state", "unknown"),
                            "created": created.strftime("%Y-%m-%d %H:%M"),
                            "url": latest.get("url", ""),
                        }
                    results[display] = {
                        "deployments_7d": total_deploys,
                        "successful": len(ready),
                        "failed": len(failed),
                        "latest": latest_info,
                    }
                else:
                    results[display] = {"error": f"Project not found"}
            except Exception as e2:
                results[display] = {"error": str(e2)}
        except Exception as e:
            results[display] = {"error": str(e)}

    return results


if __name__ == "__main__":
    report = fetch_vercel_report()
    print(json.dumps(report, indent=2, default=str))

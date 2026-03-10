"""
MongoDB data fetcher for weekly report.
Connects to benchmarked (CyberMBA) and teamdesk clusters.
Returns: user counts, new users this week, any anomalies.
"""

import json
from datetime import datetime, timedelta
from pymongo import MongoClient

CREDS_PATH = "/home/asaussier/.openclaw/credentials/mongodb.json"


def _load_uris():
    with open(CREDS_PATH) as f:
        return json.load(f)


def _safe_count_new(collection, days=7):
    """Count documents created in the last N days, trying common date fields."""
    cutoff = datetime.utcnow() - timedelta(days=days)
    for field in ["createdAt", "created_at", "dateCreated", "created"]:
        try:
            count = collection.count_documents({field: {"$gte": cutoff}})
            if count > 0:
                return count, field
        except Exception:
            continue
    return 0, None


def fetch_mongo_report():
    uris = _load_uris()
    results = {}

    # --- Benchmarked (CyberMBA) ---
    try:
        client = MongoClient(uris["benchmarked"], serverSelectionTimeoutMS=6000)
        db = client["test"]

        users = db["users"]
        total_users = users.count_documents({})
        new_users, date_field = _safe_count_new(users)

        certs = db["certifications"]
        total_certs = certs.count_documents({})

        test_results = db["n2ktestresults"]
        total_tests = test_results.count_documents({})
        new_tests, _ = _safe_count_new(test_results)

        partners = db["partnercompanies"]
        total_partners = partners.count_documents({})

        results["benchmarked"] = {
            "total_users": total_users,
            "new_users_7d": new_users,
            "total_certifications": total_certs,
            "total_test_results": total_tests,
            "new_test_results_7d": new_tests,
            "total_partner_companies": total_partners,
        }
        client.close()
    except Exception as e:
        results["benchmarked"] = {"error": str(e)}

    # --- TeamDesk ---
    try:
        client = MongoClient(uris["teamdesk"], serverSelectionTimeoutMS=6000)
        db = client["Resourcing-app-demo"]

        users = db["users"]
        total_users = users.count_documents({})
        new_users, _ = _safe_count_new(users)

        orgs = db["organizations"]
        total_orgs = orgs.count_documents({})
        new_orgs, _ = _safe_count_new(orgs)

        projects = db["projects"]
        total_projects = projects.count_documents({})
        new_projects, _ = _safe_count_new(projects)

        consultants = db["consultants"]
        total_consultants = consultants.count_documents({})

        results["teamdesk"] = {
            "total_users": total_users,
            "new_users_7d": new_users,
            "total_organizations": total_orgs,
            "new_organizations_7d": new_orgs,
            "total_projects": total_projects,
            "new_projects_7d": new_projects,
            "total_consultants": total_consultants,
        }
        client.close()
    except Exception as e:
        results["teamdesk"] = {"error": str(e)}

    return results


if __name__ == "__main__":
    report = fetch_mongo_report()
    print(json.dumps(report, indent=2))

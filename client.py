"""Python 3.9+. Only --send makes a billable request."""
import argparse
import http.client
import json
import os
from pathlib import Path

HOST = "match-ksef-group-payments.p.rapidapi.com"
HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument("--send", action="store_true", help="Send one paid request")
    if not parser.parse_args().send:
        print("Saved example only. Use --send to call RapidAPI.")
        print((HERE / "response.json").read_text(encoding="utf-8").strip())
        return
    key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not key:
        parser.error("Set RAPIDAPI_KEY in your server environment.")
    payload = json.loads((HERE / "request.json").read_text(encoding="utf-8"))
    connection = http.client.HTTPSConnection(HOST, timeout=30)
    try:
        connection.request("POST", "/", body=json.dumps(payload), headers={
            "Content-Type": "application/json",
            "X-RapidAPI-Host": HOST,
            "X-RapidAPI-Key": key,
        })
        response = connection.getresponse()
        if not 200 <= response.status < 300:
            raise SystemExit(f"RapidAPI returned HTTP {response.status}. Check the plan and request.")
        result = json.load(response)
        if result.get("errors") or not (result.get("data") or {}).get("checkGroupReceipt"):
            raise SystemExit("Check the GraphQL schema and variables. No complete result.")
        print(json.dumps(result["data"]["checkGroupReceipt"], indent=2, ensure_ascii=False))
    except (OSError, http.client.HTTPException, ValueError, AttributeError):
        raise SystemExit("No usable response. Check connectivity and usage before retrying.") from None
    finally:
        connection.close()


if __name__ == "__main__":
    main()

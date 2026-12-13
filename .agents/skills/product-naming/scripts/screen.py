"""Screen explicit search terms or domain names. Requires only Python 3."""
import argparse
import json
import re
import time
from datetime import datetime, timezone
from http.client import HTTPException
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen


def read_json(url):
    with urlopen(url, timeout=15) as response:
        return json.load(response)


def normalized(text):
    return "".join(c for c in text.casefold() if c.isalnum())


def apple(term, country, entity):
    query = urlencode(dict(term=term, country=country, entity=entity, limit=100))
    url = "https://itunes.apple.com/search?" + query
    hits = read_json(url)["results"]
    titles = [hit["trackName"] for hit in hits]
    matches = [hit for hit in hits if normalized(term) in normalized(hit["trackName"])]
    return {
        "returned": len(hits),
        "at_limit": len(hits) >= 100,
        "first_titles": titles[:5],
        "title_contains": [dict(title=h["trackName"], url=h.get("trackViewUrl")) for h in matches],
        "query": url,
    }


def domain(name, registries):
    host = name.rstrip(".").encode("idna").decode().lower()
    if "." not in host or any(not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", part)
                              for part in host.split(".")):
        raise ValueError("Expected a bare domain")
    base = registries.get(host.rsplit(".", 1)[1])
    if not base:
        raise ValueError("No HTTPS RDAP registry found")
    url = base.rstrip("/") + "/domain/" + host
    try:
        record = read_json(url)
    except HTTPError as error:
        if error.code != 404 or error.headers.get_content_type() != "application/rdap+json":
            raise
        return {"status": "no registry record", "query": url}
    if record.get("ldhName", "").lower() != host:
        raise ValueError("Unexpected registry reply")
    return {"status": "registered", "query": url}


def report(context, lookup, *args):
    try:
        result = lookup(*args)
    except (OSError, HTTPException, ValueError, KeyError, TypeError, AttributeError) as error:
        result = {"status": "unknown", "reason": str(error)}
    print(json.dumps({**context, **result}, ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    store = commands.add_parser("apple")
    store.add_argument("terms", nargs="+")
    store.add_argument("--countries", default="au,us", help="Comma-separated country codes")
    store.add_argument("--entities", default="macSoftware,software", help="Comma-separated Apple entities")
    commands.add_parser("domains").add_argument("names", nargs="+")
    args = parser.parse_args()
    print(json.dumps({"checked_utc": datetime.now(timezone.utc).isoformat()}))
    if args.mode == "apple":
        for country in args.countries.split(","):
            for entity in args.entities.split(","):
                for term in args.terms:
                    report(dict(term=term, country=country, entity=entity), apple, term, country, entity)
                    time.sleep(3.1)
    else:
        try:
            services = read_json("https://data.iana.org/rdap/dns.json")["services"]
        except (OSError, HTTPException, ValueError, KeyError, TypeError) as error:
            parser.exit(1, f"All domains unknown. Registry discovery failed. {error}\n")
        registries = {tld: url for tlds, urls in services for tld in tlds
                      for url in urls if url.startswith("https://")}
        for name in args.names:
            report(dict(domain=name), domain, name, registries)
            time.sleep(1.2)


if __name__ == "__main__":
    main()

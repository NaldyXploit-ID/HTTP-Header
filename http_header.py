#!/usr/bin/env python3
"""
HTTP Header Inspector - simple example
Usage: python3 http_header.py https://example.com
"""
import sys
from urllib.request import Request, urlopen

def fetch(url):
    headers = {"User-Agent":"naldyxploit-http/0.1"}
    req = Request(url, headers=headers, method='GET')
    with urlopen(req, timeout=8) as r:
        return dict(r.getheaders())

def main():
    if len(sys.argv)<2:
        print("Usage: python3 http_header.py <url>")
        sys.exit(1)
    headers = fetch(sys.argv[1])
    for k,v in headers.items():
        print(f"{k}: {v}")

if __name__=="__main__":
    main()

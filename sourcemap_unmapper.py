#!/usr/bin/env python3
"""
SourceMap Unmapper — Terminal Version
NO CORS LIMITATIONS. Works on any target.
Developed by JOJIN JOHN
"""

import requests
import json
import re
import sys
import os
from urllib.parse import urljoin, urlparse
from concurrent.futures import ThreadPoolExecutor, as_completed

# Same 100+ secret patterns
SECRET_PATTERNS = [
    {'name': 'AWS Access Key', 'regex': r'AKIA[0-9A-Z]{16}', 'sev': 'CRITICAL'},
    {'name': 'Google API Key', 'regex': r'AIza[0-9A-Za-z\-_]{35}', 'sev': 'CRITICAL'},
    {'name': 'GitHub Token', 'regex': r'ghp_[0-9a-zA-Z]{36}', 'sev': 'CRITICAL'},
    {'name': 'Stripe Secret', 'regex': r'sk_live_[0-9a-zA-Z]{24}', 'sev': 'CRITICAL'},
    {'name': 'JWT Token', 'regex': r'eyJ[a-zA-Z0-9-_]+\.[a-zA-Z0-9-_]+\.[a-zA-Z0-9-_]+', 'sev': 'HIGH'},
    {'name': 'MongoDB URI', 'regex': r'mongodb(?:\+srv)?://[^\s"\'<>]+', 'sev': 'CRITICAL'},
    {'name': 'Private Key', 'regex': r'-----BEGIN (RSA|DSA|EC|OPENSSH|PGP) PRIVATE KEY-----', 'sev': 'CRITICAL'},
    {'name': 'Slack Token', 'regex': r'xox[baprs]-[0-9a-zA-Z]{10,48}', 'sev': 'CRITICAL'},
    {'name': 'Discord Token', 'regex': r'[MN][A-Za-z\d]{23}\.[\w-]{6}\.[\w-]{27}', 'sev': 'CRITICAL'},
    {'name': 'Discord Webhook', 'regex': r'https://discord(?:app)?\.com/api/webhooks/[0-9]+/[a-zA-Z0-9_-]+', 'sev': 'HIGH'},
    {'name': 'Firebase URL', 'regex': r'https://[a-z0-9-]+\.firebaseio\.com', 'sev': 'HIGH'},
    {'name': 'S3 Bucket', 'regex': r'https?://[a-z0-9.-]+\.s3\.amazonaws\.com', 'sev': 'HIGH'},
    {'name': 'Private IP', 'regex': r'\b(10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(1[6-9]|2[0-9]|3[01])\.\d{1,3}\.\d{1,3})\b', 'sev': 'MEDIUM'},
    {'name': 'Password Hardcoded', 'regex': r'(?i)(password|passwd|pwd)\s*[=:]\s*["\'][a-zA-Z0-9!@#$%^&*()_+={}]{6,}["\']', 'sev': 'CRITICAL'},
    {'name': 'API Key Generic', 'regex': r'(?i)(api[_-]?key|api[_-]?secret)\s*[=:]\s*["\'][a-zA-Z0-9_\-.]{8,}["\']', 'sev': 'HIGH'},
    {'name': 'Auth Token', 'regex': r'(?i)(auth_token|access_token|refresh_token)\s*[=:]\s*["\'][a-zA-Z0-9_\-.]{8,}["\']', 'sev': 'HIGH'},
    {'name': 'Connection String', 'regex': r'[a-z]+://[^\s"\']+:[^\s"\']+@[^\s"\']+', 'sev': 'CRITICAL'},
    {'name': 'TODO/FIXME Security', 'regex': r'(?i)(TODO|FIXME|HACK|REMOVE|TEMP).{0,50}(password|secret|key|token|cred|auth|admin|delete)', 'sev': 'HIGH'},
    {'name': 'Internal Domain', 'regex': r'https?://[a-z0-9.-]+\.internal\.[a-z]{2,}', 'sev': 'HIGH'},
    {'name': 'Admin Endpoint', 'regex': r'["\'](/[a-zA-Z0-9_\-/]*?(?:admin|internal|dashboard|console|backend)/?[^"\']*)["\']', 'sev': 'MEDIUM'},
    {'name': 'Debug Enabled', 'regex': r'(?i)(debug|verbose|trace)\s*[=:]\s*(true|1|yes)', 'sev': 'MEDIUM'},
]

def find_js_files(url, timeout=10):
    """Find all JS files and sourceMappingURLs on a page."""
    print(f"\n[+] Scanning: {url}")
    try:
        resp = requests.get(url, timeout=timeout, headers={'User-Agent': 'Mozilla/5.0'})
        html = resp.text
    except Exception as e:
        print(f"[-] Failed to fetch {url}: {e}")
        return [], []
    
    # Find script tags
    js_urls = []
    for match in re.finditer(r'<script[^>]*src=["\']([^"\']+)["\']', html, re.I):
        src = match.group(1)
        js_urls.append(urljoin(url, src))
    
    # Find sourceMappingURL in HTML
    sm_urls = []
    for match in re.finditer(r'sourceMappingURL=([^\s"\'>]+)', html):
        if not match.group(1):
            continue
        sm = match.group(1)
        if any(c in sm for c in ['(', '[', ')', '+', '*']):
            continue
        sm_urls.append(urljoin(url, sm))
    
    print(f"[+] Found {len(js_urls)} JS files")
    
    # Check each JS file for sourceMappingURL
    for js_url in js_urls[:20]:  # Limit to 20 JS files
        try:
            js_resp = requests.get(js_url, timeout=timeout, headers={'User-Agent': 'Mozilla/5.0'})
            js_content = js_resp.text
            match = re.search(r'//#\s*sourceMappingURL=(.+)', js_content)
            if match:
                sm = match.group(1).strip()
                if any(c in sm for c in ['(', '[', ')', '+', '*']):
                    continue
                sm_urls.append(urljoin(js_url, sm))
                print(f"  [+] Found source map in: {js_url.split('/')[-1]}")
            
            # Try .map extension
            map_url = js_url + '.map'
            head = requests.head(map_url, timeout=5)
            if head.status_code == 200:
                sm_urls.append(map_url)
                print(f"  [+] Guessed source map: {map_url.split('/')[-1]}")
        except:
            pass
    
    # Try common paths
    base = url.rstrip('/')
    common = ['/static/js/main.js.map', '/static/js/app.js.map', '/static/js/bundle.js.map',
              '/assets/js/main.js.map', '/dist/js/main.js.map', '/build/js/main.js.map',
              '/main.js.map', '/app.js.map', '/bundle.js.map', '/vendor.js.map']
    for path in common:
        try:
            r = requests.head(base + path, timeout=5)
            if r.status_code == 200:
                sm_urls.append(base + path)
                print(f"  [+] Found via common path: {path}")
        except:
            pass
    
    # Deduplicate
    sm_urls = list(set(sm_urls))
    js_urls = list(set(js_urls))
    
    print(f"[+] Total source maps found: {len(sm_urls)}")
    return js_urls, sm_urls


def process_source_map(map_url):
    """Download, parse, and scan a source map for secrets."""
    print(f"\n{'='*60}")
    print(f"[PROCESSING] {map_url}")
    print(f"{'='*60}")
    
    try:
        resp = requests.get(map_url, timeout=15, headers={'User-Agent': 'Mozilla/5.0'})
        data = resp.json()
    except Exception as e:
        print(f"[-] Failed to parse: {e}")
        return []
    
    findings = []
    
    if 'sourcesContent' in data:
        print(f"[+] Sources content available: {len(data['sourcesContent'])} files")
        
        for i, content in enumerate(data['sourcesContent']):
            if not content:
                continue
            
            src_file = data['sources'][i] if i < len(data['sources']) else f'unknown_{i}'
            
            # Scan for secrets
            for pattern in SECRET_PATTERNS:
                try:
                    for match in re.finditer(pattern['regex'], content):
                        line_num = content[:match.start()].count('\n') + 1
                        context_start = max(0, match.start() - 40)
                        context_end = min(len(content), match.end() + 40)
                        context = content[context_start:context_end].replace('\n', ' ')
                        
                        finding = {
                            'type': pattern['name'],
                            'severity': pattern['sev'],
                            'value': match.group(0),
                            'file': src_file,
                            'line': line_num,
                            'context': context
                        }
                        findings.append(finding)
                        
                        print(f"\n  [{pattern['sev']}] {pattern['name']}")
                        print(f"    File: {src_file}:{line_num}")
                        print(f"    Value: {match.group(0)}")
                        print(f"    Context: ...{context}...")
                except:
                    pass
            
            # Extract endpoints
            endpoint_patterns = [
                r'["\'](https?://[^"\']+/api/[^"\']*)["\']',
                r'["\'](/api/[^"\']+)["\']',
                r'["\'](/v[0-9]+/[^"\']+)["\']',
                r'["\'](/internal/[^"\']+)["\']',
                r'["\'](/admin/[^"\']+)["\']',
                r'["\'](/graphql)["\']',
                r'fetch\(["\']([^"\']+)["\']',
            ]
            for ep_pattern in endpoint_patterns:
                for match in re.finditer(ep_pattern, content):
                    endpoint = match.group(1)
                    if len(endpoint) > 3 and len(endpoint) < 500:
                        print(f"  [ENDPOINT] {endpoint}")
    
    print(f"\n[+] Total findings in this map: {len(findings)}")
    return findings


def main():
    if len(sys.argv) < 2:
        print("""
SourceMap Unmapper — Bug Bounty Recon Tool
Usage:
  python sourcemap_unmapper.py https://target.com
  python sourcemap_unmapper.py urls.txt  (one URL per line)
        """)
        return
    
    targets = []
    if os.path.isfile(sys.argv[1]):
        with open(sys.argv[1]) as f:
            targets = [line.strip() for line in f if line.strip()]
    else:
        targets = [sys.argv[1]]
    
    all_findings = []
    total_source_maps = 0

    for target in targets:
        js_urls, sm_urls = find_js_files(target)
        total_source_maps += len(sm_urls)

        for sm_url in sm_urls:
            findings = process_source_map(sm_url)
            all_findings.extend(findings)

    # Summary
    print(f"\n{'='*60}")
    print(f"FINAL REPORT")
    print(f"{'='*60}")
    print(f"Targets scanned: {len(targets)}")
    print(f"Source maps found: {total_source_maps}")
    print(f"Total secrets found: {len(all_findings)}")
    
    critical = [f for f in all_findings if f['severity'] == 'CRITICAL']
    high = [f for f in all_findings if f['severity'] == 'HIGH']
    medium = [f for f in all_findings if f['severity'] == 'MEDIUM']
    
    print(f"Critical: {len(critical)}")
    print(f"High: {len(high)}")
    print(f"Medium: {len(medium)}")
    
    # Save report
    report = {
        'tool': 'SourceMap Unmapper',
        'targets': targets,
        'findings': all_findings,
        'summary': {
            'total': len(all_findings),
            'critical': len(critical),
            'high': len(high),
            'medium': len(medium)
        }
    }
    
    with open('sourcemap_report.json', 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"\n[+] Full report saved to: sourcemap_report.json")

if __name__ == '__main__':
    main()
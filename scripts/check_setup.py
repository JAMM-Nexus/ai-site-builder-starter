#!/usr/bin/env python3
"""
Verify that all credentials and integrations are configured correctly.
Run this after filling in .env to confirm everything works.
"""
import os
import sys
import json
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent.parent / '.env')

OK = "✅"
FAIL = "❌"
WARN = "⚠️ "

results = []


def check(label: str, ok: bool, detail: str = ''):
    icon = OK if ok else FAIL
    msg = f"{icon} {label}"
    if detail:
        msg += f"\n   {detail}"
    results.append((ok, msg))
    print(msg)
    return ok


def check_env_vars():
    print("\n📋 Environment Variables")
    print("─" * 40)
    required = [
        ('CLOUDFLARE_API_TOKEN', 'CF API token'),
        ('CLOUDFLARE_ACCOUNT_ID', 'CF Account ID'),
        ('CF_PAGES_PROJECT_NAME', 'CF Pages project name'),
        ('NAMECHEAP_API_KEY', 'Namecheap API key'),
        ('NAMECHEAP_USERNAME', 'Namecheap username'),
        ('NAMECHEAP_IP', 'Public IP for Namecheap whitelist'),
        ('DOMAIN', 'Your domain (e.g. mysite.com)'),
    ]
    all_ok = True
    for key, desc in required:
        val = os.getenv(key)
        ok = bool(val and val != f'your_{key.lower()}_here')
        check(f"{desc} ({key})", ok, '' if ok else f"→ Set {key} in .env")
        all_ok = all_ok and ok
    return all_ok


def check_cf_api():
    print("\n☁️  Cloudflare API")
    print("─" * 40)
    try:
        import requests
    except ImportError:
        import subprocess
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'requests', '-q'], check=True)
        import requests

    token = os.getenv('CLOUDFLARE_API_TOKEN')
    account_id = os.getenv('CLOUDFLARE_ACCOUNT_ID')
    project_name = os.getenv('CF_PAGES_PROJECT_NAME')

    if not token:
        check("CF API token", False, "→ Set CLOUDFLARE_API_TOKEN in .env")
        return

    # Verify token
    resp = requests.get(
        'https://api.cloudflare.com/client/v4/user/tokens/verify',
        headers={'Authorization': f'Bearer {token}'}
    )
    ok = resp.ok and resp.json().get('success')
    check("CF API token valid", ok,
          '' if ok else f"→ Regenerate token at dash.cloudflare.com → My Profile → API Tokens")

    if not ok or not account_id or not project_name:
        return

    # Check Pages project exists
    resp = requests.get(
        f'https://api.cloudflare.com/client/v4/accounts/{account_id}/pages/projects/{project_name}',
        headers={'Authorization': f'Bearer {token}'}
    )
    ok = resp.ok and resp.json().get('success')
    check(f"CF Pages project '{project_name}' exists", ok,
          '' if ok else f"→ Create project at dash.cloudflare.com → Pages → Create project")


def check_namecheap_api():
    print("\n🌐 Namecheap API")
    print("─" * 40)
    try:
        import requests
    except ImportError:
        import subprocess
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'requests', '-q'], check=True)
        import requests

    api_key = os.getenv('NAMECHEAP_API_KEY')
    username = os.getenv('NAMECHEAP_USERNAME')
    client_ip = os.getenv('NAMECHEAP_IP')
    domain = os.getenv('DOMAIN')

    if not all([api_key, username, client_ip, domain]):
        check("Namecheap credentials", False, "→ Fill in NAMECHEAP_* vars in .env")
        return

    params = {
        'ApiUser': username, 'ApiKey': api_key,
        'UserName': username, 'ClientIp': client_ip,
        'Command': 'namecheap.users.getBalances',
    }
    url = 'https://api.namecheap.com/xml.response?' + urllib.parse.urlencode(params)

    try:
        resp = requests.get(url, timeout=15)
        root = ET.fromstring(resp.text)
        ns = {'nc': 'http://api.namecheap.com/xml.response'}
        errors = root.findall('.//nc:Error', ns)
        ok = not errors and resp.ok
        if errors:
            msg = errors[0].text
            if '1011150' in msg or 'IP' in msg:
                check("Namecheap API connected", False,
                      f"→ Whitelist your IP ({client_ip}) at namecheap.com → Profile → Tools → Namecheap API")
            elif '1010101' in msg or 'invalid' in msg.lower():
                check("Namecheap API connected", False, "→ Check NAMECHEAP_API_KEY and NAMECHEAP_USERNAME")
            else:
                check("Namecheap API connected", False, f"→ Error: {msg}")
        else:
            check("Namecheap API connected", ok)

        # Check domain ownership
        parts = domain.rsplit('.', 1)
        if len(parts) == 2 and ok:
            sld, tld = parts
            params2 = {**params,
                       'Command': 'namecheap.domains.getInfo',
                       'DomainName': domain}
            url2 = 'https://api.namecheap.com/xml.response?' + urllib.parse.urlencode(params2)
            r2 = requests.get(url2, timeout=15)
            root2 = ET.fromstring(r2.text)
            errors2 = root2.findall('.//nc:Error', ns)
            domain_ok = not errors2
            check(f"Domain '{domain}' in your account", domain_ok,
                  '' if domain_ok else f"→ Make sure {domain} is registered in this Namecheap account")
    except Exception as e:
        check("Namecheap API connected", False, f"→ Network error: {e}")


def check_site_dir():
    print("\n📁 Site Files")
    print("─" * 40)
    site_dir = Path(__file__).parent.parent / 'site'
    template_dir = Path(__file__).parent.parent / 'site-template'

    has_site = (site_dir / 'index.html').exists()
    check("site/index.html exists", has_site,
          "→ Run /new-site to build your first website" if not has_site else '')

    has_template = (template_dir / 'index.html').exists()
    check("site-template/ available", has_template)


def main():
    print("🔍 AI Site Builder — Setup Check")
    print("═" * 50)

    env_ok = check_env_vars()
    if env_ok:
        check_cf_api()
        check_namecheap_api()
    else:
        print(f"\n{WARN} Fill in .env first, then re-run this check")

    check_site_dir()

    print("\n" + "═" * 50)
    ok_count = sum(1 for ok, _ in results if ok)
    total = len(results)
    if ok_count == total:
        print(f"🎉 All {total} checks passed! You're ready to build.")
        print("   → Type /new-site [description] to create your first site")
    else:
        failed = total - ok_count
        print(f"⚠️  {failed}/{total} checks failed. Fix the issues above and re-run.")


if __name__ == '__main__':
    main()

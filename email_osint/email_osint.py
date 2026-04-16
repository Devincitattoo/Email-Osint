#!/usr/bin/env python3
"""
Email OSINT Tool - Comprehensive email reconnaissance utility
"""
import argparse
import asyncio
import sys
import json
from pathlib import Path

current_dir = Path(__file__).parent
sys.path.append(str(current_dir))

from core.validator import validate_email
from core.breach_checker import check_breaches
from core.social_discovery import find_social_accounts
from core.gravatar import get_gravatar_info
from core.domain_analyzer import analyze_domain
from core.pattern_generator import generate_patterns
from core.linkedin_correlator import find_linkedin_profiles
from core.pgp_search import search_pgp_keys
from core.paste_monitor import monitor_pastes
from core.report_generator import generate_report
from core.dark_web_monitor import monitor_dark_web
from core.whois_lookup import get_whois_info
from core.dns_enumeration import enumerate_subdomains
from core.certificate_scanner import scan_certificates
from core.threat_intel import check_threat_intel
from core.behavioral_analytics import analyze_behavior
from core.data_visualizer import create_visualizations
from core.alert_system import send_alerts
from core.exporter import export_to_json, export_to_csv

async def run_all_checks(email, organization=None):
    """Run all OSINT checks on target email"""
    print(f"[*] Starting OSINT analysis for: {email}")
    
    # Initialize results dictionary
    results = {
        'target': email,
        'validation': {},
        'breaches': [],
        'social_accounts': [],
        'gravatar': {},
        'domain_analysis': {},
        'patterns': [],
        'linkedin_profiles': [],
        'pgp_keys': [],
        'pastes': [],
        'dark_web_mentions': [],
        'whois_info': {},
        'subdomains': [],
        'certificates': [],
        'threat_intel': [],
        'behavioral_analysis': {},
        'visualizations': {}
    }
    
    # Run validation and deliverability check
    print("[+] Checking email validation and deliverability...")
    results['validation'] = await validate_email(email)
    
    # Check breaches if valid
    if results['validation'].get('valid'):
        print("[+] Checking breach databases...")
        results['breaches'] = await check_breaches(email)
    
    # Find social accounts
    print("[+] Discovering social media accounts...")
    results['social_accounts'] = await find_social_accounts(email)
    
    # Get Gravatar info
    print("[+] Extracting Gravatar profile information...")
    results['gravatar'] = await get_gravatar_info(email)
    
    # Analyze domain
    print("[+] Analyzing domain and MX records...")
    domain = email.split('@')[1]
    results['domain_analysis'] = await analyze_domain(domain)
    
    # Generate email patterns if organization provided
    if organization:
        print(f"[+] Generating email patterns for {organization}...")
        results['patterns'] = generate_patterns(organization)
    
    # Find LinkedIn profiles
    print("[+] Correlating LinkedIn profiles...")
    results['linkedin_profiles'] = await find_linkedin_profiles(email)
    
    # Search for PGP keys
    print("[+] Searching for PGP keys...")
    results['pgp_keys'] = await search_pgp_keys(email)
    
    # Monitor paste sites
    print("[+] Monitoring paste sites...")
    results['pastes'] = await monitor_pastes(email)
    
    # Dark web monitoring
    print("[+] Scanning dark web forums...")
    results['dark_web_mentions'] = await monitor_dark_web(email)
    
    # WHOIS lookup
    print("[+] Performing WHOIS lookup...")
    results['whois_info'] = await get_whois_info(domain)
    
    # DNS enumeration
    print("[+] Enumerating subdomains...")
    results['subdomains'] = await enumerate_subdomains(domain)
    
    # Certificate transparency scanning
    print("[+] Scanning certificate transparency logs...")
    results['certificates'] = await scan_certificates(domain)
    
    # Threat intelligence check
    print("[+] Checking threat intelligence feeds...")
    results['threat_intel'] = await check_threat_intel(email)
    
    # Behavioral analytics
    print("[+] Analyzing behavioral patterns...")
    results['behavioral_analysis'] = await analyze_behavior(results)
    
    # Data visualization
    print("[+] Creating data visualizations...")
    results['visualizations'] = await create_visualizations(results)
    
    return results

def main():
    parser = argparse.ArgumentParser(description='Advanced Email OSINT Tool')
    parser.add_argument('email', help='Target email address')
    parser.add_argument('-o', '--organization', help='Organization name for pattern generation')
    parser.add_argument('-r', '--report', action='store_true', help='Generate detailed report')
    parser.add_argument('--output', default='report.html', help='Report output filename')
    parser.add_argument('-a', '--alerts', action='store_true', help='Enable alerting system')
    parser.add_argument('--alert-email', help='Email for alerts')
    parser.add_argument('-j', '--json', metavar='FILENAME', help='Export results to JSON file')
    parser.add_argument('-c', '--csv', metavar='FILENAME', help='Export results to CSV file')
    
    args = parser.parse_args()
    
    # Run all checks
    results = asyncio.run(run_all_checks(args.email, args.organization))
    
    # Print summary
    print("\n[+] Analysis complete! Summary:")
    print(f"    Valid Email: {results['validation'].get('valid', False)}")
    print(f"    Breaches Found: {len(results['breaches'])}")
    print(f"    Social Accounts: {len(results['social_accounts'])}")
    print(f"    Gravatar Found: {'Yes' if results['gravatar'] else 'No'}")
    print(f"    Domain Valid: {results['domain_analysis'].get('valid_mx', False)}")
    print(f"    LinkedIn Profiles: {len(results['linkedin_profiles'])}")
    print(f"    PGP Keys: {len(results['pgp_keys'])}")
    print(f"    Paste Mentions: {len(results['pastes'])}")
    print(f"    Dark Web Mentions: {len(results['dark_web_mentions'])}")
    print(f"    Subdomains Found: {len(results['subdomains'])}")
    print(f"    Certificates Found: {len(results['certificates'])}")
    print(f"    Threat Intel Hits: {len(results['threat_intel'])}")
    
    # Generate report if requested
    if args.report:
        print(f"[+] Generating report: {args.output}")
        generate_report(results, args.output)
        print(f"[+] Report saved to {args.output}")
    
    # Export to JSON if requested
    if args.json:
        print(f"[+] Exporting results to JSON: {args.json}")
        filename = export_to_json(results, args.json)
        print(f"[+] JSON export saved to {filename}")
    
    # Export to CSV if requested
    if args.csv:
        print(f"[+] Exporting results to CSV: {args.csv}")
        filename = export_to_csv(results, args.csv)
        print(f"[+] CSV export saved to {filename}")
    
    # Send alerts if requested
    if args.alerts and args.alert_email:
        print(f"[+] Sending alerts to {args.alert_email}")
        send_alerts(results, args.alert_email)

if __name__ == '__main__':
    main()

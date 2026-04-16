# Advanced Email OSINT Framework

A comprehensive email reconnaissance framework for gathering intelligence on email addresses with extended functionality.

## Table of Contents

1. [Core Features](#core-features)
2. [Extended Features](#extended-features)
3. [Installation](#installation)
4. [Configuration](#configuration)
5. [Basic Usage](#basic-usage)
6. [Advanced Usage](#advanced-usage)
7. [Module Descriptions](#module-descriptions)
8. [Output Formats](#output-formats)
9. [Extending the Framework](#extending-the-framework)
10. [Legal Notice](#legal-notice)

## Core Features

1. **Email Validation** - Format validation and deliverability checking
2. **Breach Database Lookup** - Check HaveIBeenPwned for compromised accounts
3. **Social Media Discovery** - Find associated social media accounts
4. **Gravatar Extraction** - Retrieve profile pictures and public information
5. **Domain Analysis** - Examine MX records, SPF, and DMARC policies
6. **Pattern Generation** - Generate common email formats for organizations
7. **LinkedIn Correlation** - Find potential LinkedIn profiles
8. **PGP Key Search** - Locate published PGP keys
9. **Paste Monitoring** - Check paste sites for mentions
10. **Report Generation** - Create detailed HTML reports

## Extended Features

11. **Dark Web Monitoring** - Scan dark web forums for email mentions
12. **WHOIS Lookup** - Retrieve domain registration information
13. **DNS Enumeration** - Discover subdomains and DNS records
14. **Certificate Transparency** - Scan for domain SSL/TLS certificates
15. **Threat Intelligence** - Check against threat feeds and blacklists
16. **Behavioral Analytics** - Analyze patterns and calculate risk scores
17. **Data Visualization** - Generate charts and graphs from findings
18. **Automated Alerting** - Send notifications for critical findings
19. **JSON Export** - Export results in JSON format
20. **CSV Export** - Export results in CSV format

## Installation

```bash
# Clone the repository
git clone https://your-repo-url/email-osint-framework.git
cd email-osint-framework

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Some modules require API keys for full functionality:

1. **HaveIBeenPwned API Key**:
   - Register at [HaveIBeenPwned](https://haveibeenpwned.com/API/Key)
   - Add your API key to `core/breach_checker.py` in the `HEADERS` section

2. **Tor Proxy for Dark Web Monitoring** (Optional):
   - Install Tor Browser or Tor service
   - Configure proxy settings in `core/dark_web_monitor.py`

## Basic Usage

```bash
# Basic usage
python email_osint.py target@example.com

# With organization pattern generation
python email_osint.py target@example.com -o "Example Corp"

# Generate detailed HTML report
python email_osint.py target@example.com -r --output report.html
```

## Advanced Usage

```bash
# Export results to JSON
python email_osint.py target@example.com -j results.json

# Export results to CSV
python email_osint.py target@example.com -c results.csv

# Enable alerting system
python email_osint.py target@example.com -a --alert-email admin@company.com

# Full feature set
python email_osint.py target@example.com -o "Example Corp" -r --output report.html -j results.json -c results.csv -a --alert-email admin@company.com

# All features with custom output paths
python email_osint.py target@example.com \
  -o "Example Corp" \
  -r --output /path/to/report.html \
  -j /path/to/results.json \
  -c /path/to/results.csv \
  -a --alert-email admin@company.com
```

## Module Descriptions

| Module | Description | Dependencies |
|--------|-------------|--------------|
| `core/validator.py` | Validates email format and checks deliverability via SMTP | dnspython |
| `core/breach_checker.py` | Checks HaveIBeenPwned API for compromised accounts | httpx |
| `core/social_discovery.py` | Finds associated social media accounts | httpx |
| `core/gravatar.py` | Retrieves Gravatar profile pictures and information | httpx |
| `core/domain_analyzer.py` | Analyzes domain records (MX, A, TXT) | dnspython |
| `core/pattern_generator.py` | Generates common email formats for organizations | None |
| `core/linkedin_correlator.py` | Finds potential LinkedIn profiles | httpx |
| `core/pgp_search.py` | Searches for published PGP keys | httpx |
| `core/paste_monitor.py` | Monitors paste sites for email mentions | httpx |
| `core/dark_web_monitor.py` | Scans dark web forums (requires Tor) | httpx |
| `core/whois_lookup.py` | Performs WHOIS lookups on domains | python-whois |
| `core/dns_enumeration.py` | Discovers subdomains | dnspython |
| `core/certificate_scanner.py` | Scans certificate transparency logs | httpx |
| `core/threat_intel.py` | Checks threat intelligence feeds | httpx |
| `core/behavioral_analytics.py` | Analyzes patterns and calculates risk scores | None |
| `core/data_visualizer.py` | Creates data visualizations | matplotlib |
| `core/alert_system.py` | Sends alerts for critical findings | None |
| `core/exporter.py` | Exports results in JSON/CSV formats | None |
| `core/report_generator.py` | Generates detailed HTML reports | None |

## Output Formats

### JSON Export

The JSON export contains all collected data in a structured format:

```json
{
  "target": "target@example.com",
  "validation": {...},
  "breaches": [...],
  "social_accounts": [...],
  "gravatar": {...},
  "domain_analysis": {...},
  "patterns": [...],
  "linkedin_profiles": [...],
  "pgp_keys": [...],
  "pastes": [...],
  "dark_web_mentions": [...],
  "whois_info": {...},
  "subdomains": [...],
  "certificates": [...],
  "threat_intel": [...],
  "behavioral_analysis": {...},
  "visualizations": {...},
  "export_timestamp": "2026-04-16T12:00:00.000000"
}
```

### CSV Export

The CSV export flattens the data structure for easy analysis in spreadsheet applications. Each row represents either:
1. A single finding (e.g., one breach, one social account)
2. Summary information for singleton data

Columns include:
- `target`: The email being analyzed
- `category`: Type of finding (breach, social_account, etc.)
- `details`: Specific details about the finding
- `timestamp`: When the data was exported

### HTML Report

The HTML report provides a human-readable overview of all findings with:
- Visual separation of different categories
- Direct links to external resources
- Embedded images where applicable
- Responsive design for various screen sizes

## Extending the Framework

To add new modules to the framework:

1. Create a new Python file in the `core/` directory
2. Implement your functionality with an async function
3. Add the import statement to `email_osint.py`
4. Integrate your module in the `run_all_checks()` function
5. Add command-line arguments if needed
6. Update the README documentation

Example module structure:

```python
# core/new_module.py
import asyncio
import httpx

async def new_functionality(email):
    """Description of new functionality"""
    results = []
    
    # Implementation here
    
    return results
```

Then integrate in `email_osint.py`:

```python
# Add import
from core.new_module import new_functionality

# Add to run_all_checks()
print("[+] Running new functionality...")
results['new_findings'] = await new_functionality(email)
```

## Requirements

- Python 3.7+
- Internet connection
- DNS resolution capabilities
- Optional: Tor proxy for dark web access

## Legal Notice

This tool is for authorized security testing purposes only. Users must comply with all applicable laws and regulations. Unauthorized use is strictly prohibited.

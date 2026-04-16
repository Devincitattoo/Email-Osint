def generate_report(data, filename):
    """Generate HTML report with all findings"""
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Email OSINT Report - {data['target']}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        h1, h2 {{ color: #2c3e50; }}
        .section {{ margin-bottom: 30px; }}
        .finding {{ background: #f8f9fa; padding: 10px; margin: 10px 0; border-left: 4px solid #3498db; }}
        .avatar {{ max-width: 100px; height: auto; }}
        table {{ width: 100%; border-collapse: collapse; margin: 10px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #f2f2f2; }}
    </style>
</head>
<body>
    <h1>Email OSINT Report</h1>
    <h2>Target: {data['target']}</h2>
    
    <div class="section">
        <h3>Email Validation</h3>
        <div class="finding">
            <p><strong>Valid Format:</strong> {data['validation'].get('format_valid', False)}</p>
            <p><strong>Deliverable:</strong> {data['validation'].get('deliverable', False)}</p>
            <p><strong>SMTP Check:</strong> {data['validation'].get('smtp_check', False)}</p>
        </div>
    </div>
    
    <div class="section">
        <h3>Breach Information ({len(data['breaches'])} found)</h3>
"""
    
    for breach in data['breaches']:
        html_content += f"""        <div class="finding">
            <p><strong>{breach.get('Name', 'Unknown')}</strong> - {breach.get('BreachDate', 'Unknown Date')}</p>
            <p>{breach.get('Description', 'No description available')}</p>
            <p><strong>Data Classes:</strong> {', '.join(breach.get('DataClasses', []))}</p>
        </div>
"""
    
    html_content += """    </div>
    
    <div class="section">
        <h3>Social Media Accounts ({len(data['social_accounts'])} found)</h3>
"""
    
    for account in data['social_accounts']:
        html_content += f"""        <div class="finding">
            <p><strong>{account['platform'].capitalize()}:</strong> <a href="{account['url']}" target="_blank">{account['url']}</a></p>
        </div>
"""
    
    html_content += """    </div>
    
    <div class="section">
        <h3>Gravatar Information</h3>
"""
    
    if data['gravatar']:
        html_content += """        <div class="finding">
"""
        if 'avatar_base64' in data['gravatar']:
            html_content += f"""            <img src="data:image/jpeg;base64,{data['gravatar']['avatar_base64']}" alt="Gravatar" class="avatar"><br>
"""
        html_content += f"""            <p><strong>Name:</strong> {data['gravatar'].get('displayName', 'N/A')}</p>
            <p><strong>About:</strong> {data['gravatar'].get('aboutMe', 'N/A')}</p>
        </div>
"""
    else:
        html_content += "        <p>No Gravatar profile found.</p>\n"
    
    html_content += """    </div>
    
    <div class="section">
        <h3>Domain Analysis</h3>
        <div class="finding">
            <p><strong>Domain:</strong> {data['domain_analysis'].get('domain', 'N/A')}</p>
            <p><strong>Valid MX Records:</strong> {data['domain_analysis'].get('valid_mx', False)}</p>
            <p><strong>A Records:</strong> {', '.join(data['domain_analysis'].get('a_records', []))}</p>
"""
    
    if data['domain_analysis'].get('spf_record'):
        html_content += f"""            <p><strong>SPF Record:</strong> {data['domain_analysis']['spf_record']}</p>
"""
    
    if data['domain_analysis'].get('dmarc_record'):
        html_content += f"""            <p><strong>DMARC Record:</strong> {data['domain_analysis']['dmarc_record']}</p>
"""
    
    html_content += """        </div>
    </div>
    
    <div class="section">
        <h3>Email Patterns</h3>
"""
    
    if data['patterns']:
        html_content += "        <ul>\n"
        for pattern in data['patterns']:
            html_content += f"            <li>{pattern}</li>\n"
        html_content += "        </ul>\n"
    else:
        html_content += "        <p>No patterns generated.</p>\n"
    
    html_content += """    </div>
    
    <div class="section">
        <h3>LinkedIn Profiles ({len(data['linkedin_profiles'])} found)</h3>
"""
    
    for profile in data['linkedin_profiles']:
        html_content += f"""        <div class="finding">
            <p><a href="{profile['url']}" target="_blank">{profile['url']}</a> (Confidence: {profile['confidence']})</p>
        </div>
"""
    
    html_content += """    </div>
    
    <div class="section">
        <h3>PGP Keys ({len(data['pgp_keys'])} found)</h3>
"""
    
    for key in data['pgp_keys']:
        html_content += f"""        <div class="finding">
            <p>Found on {key['key_server']}: <a href="{key['url']}" target="_blank">View Key</a></p>
        </div>
"""
    
    html_content += """    </div>
    
    <div class="section">
        <h3>Paste Site Mentions ({len(data['pastes'])} found)</h3>
"""
    
    for paste in data['pastes']:
        html_content += f"""        <div class="finding">
            <p>Mentioned on {paste['site']}: <a href="{paste['url']}" target="_blank">View Paste</a></p>
        </div>
"""
    
    html_content += """    </div>
</body>
</html>"""
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html_content)

import asyncio

async def analyze_behavior(results):
    """Analyze behavioral patterns from collected OSINT data"""
    analysis = {
        'risk_score': 0,
        'patterns': [],
        'recommendations': []
    }
    
    # Calculate risk score based on findings
    risk_score = 0
    
    # Increase risk score for each breach found
    risk_score += len(results.get('breaches', [])) * 10
    
    # Increase for dark web mentions
    risk_score += len(results.get('dark_web_mentions', [])) * 20
    
    # Increase for paste site mentions
    risk_score += len(results.get('pastes', [])) * 5
    
    # Increase for threat intel hits
    risk_score += len(results.get('threat_intel', [])) * 15
    
    # Cap at 100
    risk_score = min(risk_score, 100)
    
    analysis['risk_score'] = risk_score
    
    # Identify patterns
    if results.get('breaches'):
        analysis['patterns'].append('History of credential exposure')
    
    if results.get('dark_web_mentions'):
        analysis['patterns'].append('Dark web presence detected')
    
    if results.get('pastes'):
        analysis['patterns'].append('Credentials shared in public pastes')
    
    # Generate recommendations
    if risk_score > 50:
        analysis['recommendations'].append('Immediate password reset recommended')
        analysis['recommendations'].append('Enable two-factor authentication')
    
    if results.get('pgp_keys'):
        analysis['recommendations'].append('Review PGP key security practices')
    
    if not results.get('domain_analysis', {}).get('spf_record'):
        analysis['recommendations'].append('Domain lacks SPF record - vulnerable to spoofing')
    
    return analysis
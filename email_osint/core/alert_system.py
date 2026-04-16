import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Alert thresholds
HIGH_RISK_THRESHOLD = 70
DARK_WEB_THRESHOLD = 1
THREAT_INTEL_THRESHOLD = 1

def send_alerts(results, recipient_email):
    """Send alerts based on critical findings"""
    alerts = []
    
    # Check for high risk score
    risk_score = results.get('behavioral_analysis', {}).get('risk_score', 0)
    if risk_score >= HIGH_RISK_THRESHOLD:
        alerts.append(f"HIGH RISK SCORE: {risk_score}/100 - Immediate attention required")
    
    # Check for dark web mentions
    dark_web_count = len(results.get('dark_web_mentions', []))
    if dark_web_count >= DARK_WEB_THRESHOLD:
        alerts.append(f"DARK WEB PRESENCE: {dark_web_count} mentions found")
    
    # Check for threat intelligence hits
    threat_count = len(results.get('threat_intel', []))
    if threat_count >= THREAT_INTEL_THRESHOLD:
        alerts.append(f"THREAT INTELLIGENCE HIT: {threat_count} threats identified")
    
    # Send email if there are alerts
    if alerts:
        _send_email_alert(recipient_email, results['target'], alerts)

def _send_email_alert(recipient, target_email, alerts):
    """Send email alert with findings"""
    # In practice, you would configure SMTP settings
    # This is a mock implementation
    
    msg = f"""
CRITICAL OSINT ALERT

Target: {target_email}

Alerts:
"""
    
    for alert in alerts:
        msg += f"- {alert}\n"
    
    msg += "\nPlease review the full report for detailed findings."
    
    print(f"[!] ALERT SENT TO {recipient}: {len(alerts)} critical findings")
    # In practice, you would actually send the email here
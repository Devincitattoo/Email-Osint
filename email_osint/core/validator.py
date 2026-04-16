import re
import socket
import smtplib
import asyncio
import dns.resolver

async def validate_email(email):
    """Validate email format and check deliverability"""
    result = {
        'valid': False,
        'format_valid': False,
        'deliverable': False,
        'mx_records': [],
        'smtp_check': False
    }
    
    # Basic format validation
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        result['format_valid'] = True
        domain = email.split('@')[1]
        
        try:
            # Check MX records
            mx_records = dns.resolver.resolve(domain, 'MX')
            result['mx_records'] = [str(mx.exchange) for mx in mx_records]
            
            if mx_records:
                # Try SMTP connection (basic check)
                mx_record = str(mx_records[0].exchange)
                try:
                    server = smtplib.SMTP(timeout=10)
                    server.connect(mx_record)
                    server.quit()
                    result['smtp_check'] = True
                except:
                    pass
                
                result['deliverable'] = True
                result['valid'] = True
        except dns.resolver.NXDOMAIN:
            pass
        except Exception:
            pass
    
    return result

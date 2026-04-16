import dns.resolver
import socket
import ipaddress

async def analyze_domain(domain):
    """Analyze domain records and infrastructure"""
    analysis = {
        'domain': domain,
        'mx_records': [],
        'a_records': [],
        'txt_records': [],
        'valid_mx': False,
        'spf_record': None,
        'dmarc_record': None
    }
    
    try:
        # Get MX records
        mx_records = dns.resolver.resolve(domain, 'MX')
        analysis['mx_records'] = [(str(mx.exchange), mx.preference) for mx in mx_records]
        analysis['valid_mx'] = len(mx_records) > 0
        
        # Get A records
        a_records = dns.resolver.resolve(domain, 'A')
        analysis['a_records'] = [str(a.address) for a in a_records]
        
        # Get TXT records (SPF, DMARC, etc.)
        txt_records = dns.resolver.resolve(domain, 'TXT')
        analysis['txt_records'] = [str(txt) for txt in txt_records]
        
        # Parse SPF and DMARC records
        for txt in analysis['txt_records']:
            if 'v=spf1' in txt:
                analysis['spf_record'] = txt
            elif 'v=DMARC1' in txt:
                analysis['dmarc_record'] = txt
    except dns.resolver.NXDOMAIN:
        pass
    except Exception:
        pass
    
    return analysis

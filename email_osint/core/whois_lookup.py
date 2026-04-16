import asyncio
import whois

async def get_whois_info(domain):
    """Perform WHOIS lookup on domain"""
    whois_info = {}
    
    try:
        # Perform WHOIS lookup
        w = whois.whois(domain)
        
        # Extract relevant information
        whois_info = {
            'domain': domain,
            'registrar': w.registrar,
            'creation_date': str(w.creation_date) if w.creation_date else None,
            'expiration_date': str(w.expiration_date) if w.expiration_date else None,
            'name_servers': w.name_servers if w.name_servers else [],
            'registrant_org': w.org,
            'registrant_country': w.country,
            'emails': w.emails if w.emails else []
        }
    except Exception as e:
        # Handle errors silently in OSINT context
        pass
    
    return whois_info
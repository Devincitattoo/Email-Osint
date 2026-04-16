import asyncio
import httpx
import json

async def scan_certificates(domain):
    """Scan certificate transparency logs for domain certificates"""
    certificates = []
    
    try:
        # Use crt.sh API to query certificate transparency logs
        url = f"https://crt.sh/?q={domain}&output=json"
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url, timeout=15)
            
            if response.status_code == 200:
                try:
                    data = response.json()
                    
                    # Process certificate information
                    for cert in data:
                        certificates.append({
                            'issuer': cert.get('issuer_name'),
                            'subject': cert.get('common_name'),
                            'not_before': cert.get('not_before'),
                            'not_after': cert.get('not_after'),
                            'serial_number': cert.get('serial_number')
                        })
                except json.JSONDecodeError:
                    pass
    except Exception:
        pass
    
    return certificates
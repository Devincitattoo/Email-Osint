import asyncio
import httpx
import re

async def find_linkedin_profiles(email):
    """Find potential LinkedIn profiles matching the email"""
    profiles = []
    
    # Extract name from email
    username = email.split('@')[0]
    name_parts = re.split(r'[._-]', username)
    
    if len(name_parts) >= 2:
        first_name = name_parts[0].capitalize()
        last_name = name_parts[-1].capitalize()
        
        # Construct potential LinkedIn URLs
        linkedin_urls = [
            f"https://linkedin.com/in/{first_name}-{last_name}",
            f"https://linkedin.com/in/{first_name}{last_name}",
            f"https://linkedin.com/in/{last_name}-{first_name}",
            f"https://linkedin.com/in/{first_name}.{last_name}"
        ]
        
        # Check which URLs exist
        async with httpx.AsyncClient() as client:
            for url in linkedin_urls:
                try:
                    response = await client.head(url, timeout=10)
                    if response.status_code in [200, 301, 302]:
                        profiles.append({
                            'url': url,
                            'confidence': 'high' if url.count(first_name) > 0 and url.count(last_name) > 0 else 'medium'
                        })
                except:
                    pass
    
    return profiles

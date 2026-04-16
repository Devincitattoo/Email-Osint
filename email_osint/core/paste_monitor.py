import asyncio
import httpx
import re

PASTE_SITES = [
    "https://pastebin.com/search?q=",
    "https://paste.ee/search/",
    "https://controlc.com/search.php?q="
]

async def monitor_pastes(email):
    """Monitor paste sites for mentions of email"""
    mentions = []
    
    async with httpx.AsyncClient() as client:
        for site in PASTE_SITES:
            try:
                search_url = site + email
                response = await client.get(search_url, timeout=10)
                
                if response.status_code == 200:
                    # Simple check for email in response
                    if email in response.text:
                        mentions.append({
                            'site': site.split('/')[2],
                            'url': search_url,
                            'timestamp': 'recent'  # Simplified
                        })
            except:
                pass
    
    return mentions

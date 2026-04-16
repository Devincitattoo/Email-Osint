import asyncio
import httpx

SOCIAL_PLATFORMS = {
    'github': 'https://github.com/',
    'twitter': 'https://twitter.com/',
    'instagram': 'https://instagram.com/',
    'facebook': 'https://facebook.com/',
    'reddit': 'https://reddit.com/user/',
    'pinterest': 'https://pinterest.com/',
    'tumblr': 'https://',
    'flickr': 'https://flickr.com/people/',
    'vimeo': 'https://vimeo.com/',
    'youtube': 'https://youtube.com/user/'
}

async def check_platform(session, platform, url_template, username):
    """Check if a social account exists on a platform"""
    try:
        url = url_template + username
        response = await session.head(url, timeout=10)
        if response.status_code in [200, 301, 302]:
            return {
                'platform': platform,
                'url': url,
                'status': 'found'
            }
    except:
        pass
    return None

async def find_social_accounts(email):
    """Discover social media accounts associated with email"""
    username = email.split('@')[0]
    found_accounts = []
    
    async with httpx.AsyncClient() as session:
        tasks = [
            check_platform(session, platform, url, username)
            for platform, url in SOCIAL_PLATFORMS.items()
        ]
        
        results = await asyncio.gather(*tasks)
        found_accounts = [result for result in results if result is not None]
    
    return found_accounts

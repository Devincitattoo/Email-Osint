import hashlib
import json
import httpx
import base64

GRAVATAR_URL = "https://www.gravatar.com/"

async def get_gravatar_info(email):
    """Get Gravatar profile information and avatar"""
    gravatar_info = {}
    
    # Create MD5 hash of email
    email_hash = hashlib.md5(email.lower().encode('utf-8')).hexdigest()
    
    try:
        # Try to get profile info
        async with httpx.AsyncClient() as client:
            profile_url = f"{GRAVATAR_URL}{email_hash}.json"
            response = await client.get(profile_url, timeout=10)
            
            if response.status_code == 200:
                profile_data = response.json()
                gravatar_info.update(profile_data.get('entry', [{}])[0])
                
        # Get avatar image
        avatar_url = f"{GRAVATAR_URL}avatar/{email_hash}?d=404"
        async with httpx.AsyncClient() as client:
            response = await client.get(avatar_url, timeout=10)
            
            if response.status_code == 200:
                # Encode image as base64 for embedding in reports
                gravatar_info['avatar_base64'] = base64.b64encode(response.content).decode('utf-8')
                gravatar_info['avatar_url'] = avatar_url
    except:
        pass
    
    return gravatar_info

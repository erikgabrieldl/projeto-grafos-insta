import json
import time
from scraper.api import get_user_data

def process_follower(follower_data):
    idx, follower, total = follower_data
    try:
        username = follower.get("username")
        if not username:
            return None
        
        print(f"[{idx}/{total}] Buscando dados de: {username}")
        user_data = get_user_data(username)
        
        if user_data:
            street, city = None, None
            address_json = user_data.get("business_address_json")
            
            if isinstance(address_json, dict):
                street = address_json.get("street_address")
                city = address_json.get("city_name")
            elif isinstance(address_json, str):
                try:
                    address_data = json.loads(address_json)
                    street = address_data.get("street_address")
                    city = address_data.get("city_name")
                except:
                    pass
                    
            time.sleep(0.3) 
            return {
                "Person username": user_data.get("username"),
                "Instagram Url": f"https://www.instagram.com/{username}/",
                "Full Name": user_data.get("full_name"),
                "Follower Count": user_data.get("edge_followed_by", {}).get("count"),
                "Following count": user_data.get("edge_follow", {}).get("count"),
                "Media count": user_data.get("edge_owner_to_timeline_media", {}).get("count"),
                "Biography": user_data.get("biography"),
                "External Url": user_data.get("external_url"),
                "Email": user_data.get("business_email"),
                "Contact Phone Number": user_data.get("business_phone_number"),
                "Address Street": street,
                "City Name": city,
                "Category": user_data.get("category_name")
            }
        return None
    except Exception as e:
        nome_err = username if 'username' in locals() else f"seguidor #{idx}"
        print(f"  -> Erro inesperado ao processar {nome_err}: {e}. Pulando...")
        return None
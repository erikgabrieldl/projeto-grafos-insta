import json
import time
from config.settings import HEADERS, QUERY_HASH_FOLLOWERS, QUERY_HASH_FOLLOWING
from scraper.client import client

def get_user_data(username):
    url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}"
    try:
        res = client.get(url, headers=HEADERS)
        if res.status_code == 200:
            return res.json()["data"]["user"]
        print(f"  -> Erro {res.status_code} ao buscar {username}. Pulando.")
    except Exception as e:
        print(f"  -> Exceção ao buscar {username}: {e}. Pulando.")
    return None

def get_user_id_from_username(username):
    data = get_user_data(username)
    return data.get("id") if data else None

def fetch_graphql_list(user_id, query_hash, list_type_key, list_name, first=50, max_pages=None, sleep_between=1.5):
    results = []
    after = None
    pages = 0
    msg = f"com limite de {max_pages} páginas" if max_pages else "TODOS"
    print(f"Iniciando busca de {msg} os {list_name} (GraphQL)...")
    
    while True:
        variables = {"id": str(user_id), "include_reel": True, "fetch_mutual": False, "first": first}
        if after:
            variables["after"] = after

        vars_encoded = json.dumps(variables, separators=(",", ":"))
        url = f"https://www.instagram.com/graphql/query/?query_hash={query_hash}&variables={vars_encoded}"
        
        try:
            res = client.get(url, headers=HEADERS)
            if res.status_code != 200:
                print(f"Erro na GraphQL ({list_name}): {res.status_code}. Pausando 60s...")
                time.sleep(60)
                continue

            data = res.json()
            if "data" not in data or "user" not in data["data"] or list_type_key not in data["data"]["user"]:
                print("Erro: Resposta inesperada da GraphQL. Verifique seu 'sessionid'.")
                break
                
            edges = data["data"]["user"][list_type_key]["edges"]
            page_info = data["data"]["user"][list_type_key]["page_info"]

            for e in edges:
                node = e.get("node")
                results.append({
                    "username": node.get("username"),
                    "full_name": node.get("full_name"),
                    "pk": node.get("id"),
                    "is_private": node.get("is_private", False)
                })

            pages += 1
            print(f"Página {pages} carregada, {len(results)} {list_name} encontrados...")
            
            if max_pages and pages >= max_pages:
                break

            if page_info.get("has_next_page"):
                after = page_info.get("end_cursor")
                time.sleep(sleep_between)
            else:
                break
                
        except Exception as e:
            print(f"Exceção na GraphQL ({list_name}): {e}")
            break
            
    return results

def get_followers(username, limit_pages=None):
    print(f"\nBuscando ID do usuário para '{username}'...")
    uid = get_user_id_from_username(username)
    if not uid:
        return []
    return fetch_graphql_list(uid, QUERY_HASH_FOLLOWERS, "edge_followed_by", "Seguidores", max_pages=limit_pages)

def get_following(username, limit_pages=None):
    uid = get_user_id_from_username(username)
    if not uid:
        return []
    return fetch_graphql_list(uid, QUERY_HASH_FOLLOWING, "edge_follow", "Seguindo", max_pages=limit_pages)
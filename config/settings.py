import os
from dotenv import load_dotenv

# Carrega as variáveis de ambiente
load_dotenv()

QUERY_HASH_FOLLOWERS = os.getenv("QUERY_HASH_FOLLOWERS")
QUERY_HASH_FOLLOWING = os.getenv("QUERY_HASH_FOLLOWING")
SESSIONID_VALUE = os.getenv("SESSIONID_VALUE")
CSRFTOKEN_VALUE = os.getenv("CSRFTOKEN_VALUE")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "X-IG-App-ID": "936619743392459"
}
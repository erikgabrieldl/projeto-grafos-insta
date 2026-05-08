import requests
from config.settings import SESSIONID_VALUE, CSRFTOKEN_VALUE

client = requests.Session()
client.cookies.set("sessionid", SESSIONID_VALUE)
client.cookies.set("csrftoken", CSRFTOKEN_VALUE)
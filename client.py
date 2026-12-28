import httpx

client = httpx.Client(proxies={"http://": "http://proxy.local"})

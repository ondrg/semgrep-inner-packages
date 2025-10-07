import httpx

def get_my_ip_address():
    return httpx.get("https://ifconfig.me").text

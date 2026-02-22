import requests
import re
import time
from urllib.parse import unquote

def extract_promocode_from_text(text):
    patterns = [
        r'promocode=([A-Za-z0-9_-]+)',
        r'promo[_-]?code=([A-Za-z0-9_-]+)',
        r'[&?]code=([A-Za-z0-9_-]+)',
    ]
    
    all_codes = []
    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        all_codes.extend(matches)
    
    unique_codes = []
    for code in all_codes:
        decoded = unquote(code)
        if decoded not in unique_codes:
            unique_codes.append(decoded)
    
    return unique_codes

def fetch_promocodes():
    url = "https://puntate.bitbotads.com/api/links"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
        'Accept': 'application/json,text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'it-IT,it;q=0.9,en-US;q=0.8,en;q=0.7',
        'Accept-Encoding': 'gzip, deflate, br',
        'Cache-Control': 'no-cache',
        'Pragma': 'no-cache',
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        promocodes = []
        
        if 'application/json' in response.headers.get('content-type', '').lower():
            try:
                json_data = response.json()
                
                def search_in_json(obj):
                    found = []
                    if isinstance(obj, dict):
                        for v in obj.values():
                            found.extend(search_in_json(v))
                    elif isinstance(obj, list):
                        for item in obj:
                            found.extend(search_in_json(item))
                    elif isinstance(obj, str):
                        found.extend(extract_promocode_from_text(obj))
                    return found
                
                promocodes = search_in_json(json_data)
            except:
                promocodes = extract_promocode_from_text(response.text)
        else:
            promocodes = extract_promocode_from_text(response.text)
        
        return list(set(promocodes))
        
    except Exception as e:
        print(f"Error: {e}")
        return []

def main():
    interval = # Inserisci in base alle prefernze tempo x il ciclo
    
    try:
        while True:
            promocodes = fetch_promocodes()
            
            if promocodes:
                print(f"Found {len(promocodes)} promocodes:")
                for code in promocodes:
                    print(f"  {code}")
            else:
                print("No promocodes found")
            
            time.sleep(interval)
            
    except KeyboardInterrupt:
        print("Bot stopped")
    except Exception as e:
        print(f"Bot error: {e}")

if __name__ == "__main__":
    main()

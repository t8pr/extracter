import sys
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def print_banner():
    banner = """\033[96m
    ================================================
               #Abo7amdan URL Extractor         
    ================================================
    \033[0m"""
    print(banner)

def extract_links(url):
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        
        print(f"\n\033[93m[*] Scanning: {url} ...\033[0m")
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        extracted_urls = set() 

        for tag in soup.find_all(href=True):
            extracted_urls.add(urljoin(url, tag['href']))
            
        for tag in soup.find_all(src=True):
            extracted_urls.add(urljoin(url, tag['src']))

        print(f"\033[92m[+] Success! Found {len(extracted_urls)} unique URLs/Paths:\033[0m\n")
        
        for link in sorted(extracted_urls):
            print(f"\033[90m>\033[0m {link}")

    except Exception as e:
        print(f"\n\033[91m[-] Error occurred: {e}\033[0m")

def main():
    print_banner()
    print("\033[1;37mType 'exit' or 'quit' at any time to close the tool.\033[0m\n")
    
    while True:
        try:
            target_url = input("\033[1;32m[#Abo7amdan] \033[97mEnter Target URL \033[90m» \033[0m").strip()
            
            if target_url.lower() in ['exit', 'quit']:
                print("\n\033[96mClosing #Abo7amdan... See ya!\033[0m")
                sys.exit(0)
                
            if not target_url:
                continue
                
            if not target_url.startswith(("http://", "https://")):
                target_url = "http://" + target_url
                
            extract_links(target_url)
            print("\n" + "\033[90m-\033[0m"*50 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n\033[96mClosing #Abo7amdan... See ya!\033[0m")
            sys.exit(0)

if __name__ == "__main__":
    main()
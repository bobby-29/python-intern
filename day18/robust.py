'''
Task 7: Web Scraper with Robust Exception Handling Create a web scraper that handles: 
● Network exceptions (requests.ConnectionError, requests.Timeout) 
● HTTP status code exceptions 
● Parsing errors (BeautifulSoup exceptions) 
● Rate limiting with custom retry logic 
● Graceful degradation when services are unavailable.
'''
url = "https://example.com"
retries = 3
for _ in range(retries):
    try:
        r = requests.get(url, timeout=5); r.raise_for_status()
        print(BeautifulSoup(r.text, "html.parser").title.string); break
    except (requests.ConnectionError, requests.Timeout):
        print("Network issue, retrying..."); time.sleep(2)
    except requests.HTTPError as e: print("HTTP Error:", e); break
    except Exception: print("Parsing error"); break
else:
    print("Service unavailable")
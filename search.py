import json
import time
from googlesearch import search

def run_scraper(input_json_path, output_json_path):
    """Reads generic Dorks, injects industry variables, and prepares payload for Zapier/n8n."""
    print("[*] Loading Google Dorks Configuration...")
    with open(input_json_path, 'r') as f:
        config = json.load(f)
    
    variables = config.get("variables", {})
    industry = variables.get("industry_target", "unknown_industry")
    raw_dorks = config.get("dorks", {})
    
    raw_osint_data = {
        "metadata": {"industry": industry, "status": "scraped"},
        "scraped_urls": {}
    }

    print(f"[*] Starting OSINT Gathering for: {industry}")
    
    for category, raw_query in raw_dorks.items():
        # Inject the agnostic variables into the dork string
        formatted_query = raw_query.format(**variables)
        
        print(f"    -> Scraping: {category}")
        print(f"       [Query: {formatted_query}]")
        
        raw_osint_data["scraped_urls"][category] = []
        
        try:
            # stop=3 limits to top 3 hits. pause=3 prevents IP bans.
            results = search(formatted_query, stop=3, pause=3)
            for url in results:
                raw_osint_data["scraped_urls"][category].append(url)
        except Exception as e:
            print(f"    [!] Error on {category}: {e}")
            
        time.sleep(5) # Rate limiting to protect your IP

    # Output this JSON so Zapier/n8n can pick it up and send to the AI Agent
    with open(output_json_path, 'w') as f:
        json.dump(raw_osint_data, f, indent=4)
        
    print(f"\n[+] Scraping complete. Payload ready for n8n at: {output_json_path}")

if __name__ == "__main__":
    # In a real run, ensure input_dorks.json exists in the directory.
    # run_scraper('input_dorks.json', 'raw_osint_payload.json')
    pass
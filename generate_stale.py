#!/usr/bin/env python3
"""Generate Markdown list of ALL stale Left-to-Solve dossiers from wiki API."""

import json
import sys
import time
import urllib.request
from datetime import datetime

OUTPUT_FILE = sys.argv[1] if len(sys.argv) > 1 else 'stale-dossiers.md'
API_BASE = "https://wiki.lefttosolve.com/api/tasks"
LIMIT = 100  # API returns exactly this many per page
RATE_LIMIT_DELAY = 2  # Delay between requests to avoid rate limiting (seconds)

def fetch_api(url):
    """Fetch JSON from the wiki API with rate limiting."""
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    
    # Apply artificial delay to avoid HTTP 429 rate limits
    time.sleep(RATE_LIMIT_DELAY)
    
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode('utf-8'))
            return result
    except Exception as e:
        if hasattr(e, 'code') and e.code == 429:
            print(f"Warning: Rate limited (HTTP 429). Will retry with delay...")
            time.sleep(RATE_LIMIT_DELAY * 5)  # Longer delay on rate limit
        
        return None

def generate_markdown(initial_data, output_file):
    """Generate Markdown from API data with proper pagination support."""
    
    if initial_data is not None:
        if 'tasks' in initial_data and isinstance(initial_data['tasks'], list):
            problems = initial_data['tasks']
        elif 'items' in initial_data and isinstance(initial_data['items'], list):
            problems = initial_data['items']
        else:
            print("Warning: Could not find tasks or items array")
            return None
    
    total_count = initial_data.get('total', 0)
    has_more = initial_data.get('hasMore', False)
    
    with open(output_file, 'w') as f:
        CURRENT_DATE = datetime.now().strftime('%Y-%m-%d')
        
        # Start Markdown file header
        f.write('# Stale Left-to-Solve Dossiers\n\n')
        f.write(f'**Last updated: {CURRENT_DATE}**\n\n')
        f.write('These are problems marked as **stale** on the [Left-to-Solve wiki](https://wiki.lefttosolve.com)\n\n')
        
        # Pagination loop - fetch all pages until done with proper offset tracking
        OFFSET = 0
        PAGE_COUNT = 0
        
        while has_more is True or (OFFSET < total_count):
            PAGE_COUNT += 1
            
            # Build URL with offset parameter using + for proper query string concatenation
            url = API_BASE + "?state=stale&offset=" + str(OFFSET) + "&limit=" + str(LIMIT)
            
            # Fetch API data - first iteration uses initial_data, subsequent fetch from API
            if PAGE_COUNT == 1 and initial_data is not None:
                tasks = list(initial_data.get('tasks', [])) or []
                current_total = initial_data.get('total', total_count)
                has_more = initial_data.get('hasMore', False)
            else:
                data_page = fetch_api(url)
                if data_page is None:
                    print("Error fetching data, breaking loop")
                    break
                tasks = list(data_page.get('tasks', [])) or []
                current_total = data_page.get('total', 0)
                has_more = data_page.get('hasMore', False)
            
            # Write page header and items to Markdown file
            f.write(f'<!-- Page {PAGE_COUNT} of {(current_total // LIMIT) + 1} -->\n\n')
            
            for item in tasks:
                pid = item.get('problem', 'N/A') or item.get('problemId', 'Unknown')
                
                f.write('### [' + str(pid) + '](' + f'https://wiki.lefttosolve.com/api/task/{pid}' + ')\n\n')
                state = item.get('state', 'N/A')
                deadline = item.get('deadline', 'N/A')
                dueDate = item.get('dueDate', 'N/A')
                f.write(f'*State*: `{state}` • *Deadline*: {deadline}, *Due date*: {dueDate}\n\n')
                
                if item.get('title'):
                    title = item['title']
                    f.write(f'**Title**: {title}\n\n')
            
            # Increment offset for NEXT page and apply rate limiting delay
            OFFSET += LIMIT
        
        print(f"\nPagination complete. Processed {PAGE_COUNT} pages")
    
    return total_count  # Return the authoritative count from API

def main():
    """Generate Markdown from API data with pagination support."""
    
    # Initial fetch - will start the chain for pagination
    data = fetch_api(f"{API_BASE}?state=stale&offset=0&limit={LIMIT}")
    
    if not data:
        sys.exit(1)
    
    total_count = data.get('total', 0)
    has_more = data.get('hasMore', False)
    
    print(f"Initial API response: total={total_count}, hasMore={has_more}")
    print("Starting pagination...")
    
    problems_count = generate_markdown(data, OUTPUT_FILE)
    
    print(f"\n✓ Successfully wrote stale dossier list to: {OUTPUT_FILE}")
    print(f"  Total items processed: {problems_count}")

if __name__ == '__main__':
    main()

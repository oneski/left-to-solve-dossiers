#!/usr/bin/env python3
"""Generate Markdown list of stale Left-to-Solve dossiers from wiki API."""

import json
import sys
from datetime import datetime

OUTPUT_FILE = sys.argv[1] if len(sys.argv) > 1 else 'stale-dossiers.md'
API_URL = "https://wiki.lefttosolve.com/api/tasks?state=stale&offset=0&limit=100"

def fetch_json(url):
    """Fetch JSON from API using urllib with proper user agent."""
    import urllib.request
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.loads(response.read().decode('utf-8'))
            return data
    except Exception as e:
        print(f"Error fetching API: {e}")
        return None

def generate_markdown(data, output_file):
    """Generate Markdown from API data."""
    if 'tasks' in data and isinstance(data['tasks'], list):
        problems = data['tasks']
    elif 'items' in data and isinstance(data['items'], list):
        problems = data['items']
    else:
        print("Warning: Could not find tasks or items array")
        return None
    
    with open(output_file, 'w') as f:
        f.write('# Stale Left-to-Solve Dossiers\n\n')
        f.write(f'**Last updated: {datetime.now().strftime("%Y-%m-%d")}**\n\n')
        
        for item in problems:
            pid = item.get('problem', 'N/A') or item.get('problemId', 'Unknown')
            
            f.write('### [' + str(pid) + '](' + f'https://wiki.lefttosolve.com/api/task/{pid}' + ')\n\n')
            state = item.get('state', 'N/A')
            deadline = item.get('deadline', 'N/A')
            dueDate = item.get('dueDate', 'N/A')
            f.write(f'*State*: `{state}` • *Deadline*: {deadline}, *Due date*: {dueDate}\n\n')
            
            if item.get('title'):
                title = item['title']
                f.write(f'**Title**: {title}\n\n')
    
    return len(problems)

def main():
    # No output here - fetch and generate are silent
    
    data = fetch_json(API_URL)
    
    if not data:
        sys.exit(1)
    
    problems_count = generate_markdown(data, OUTPUT_FILE)
    
    if problems_count is None:
        sys.exit(1)
    
    print(f"✓ Successfully wrote stale dossier list to: {OUTPUT_FILE}")
    print(f"  Total items processed: {problems_count}")

if __name__ == '__main__':
    main()

#!/bin/bash
# Script to fetch stale dossiers from the wiki API and generate a Markdown list
# Usage: ./generate-stale-list.sh [output-file.md]

OUTPUT_FILE="${1:-stale-dossiers.md}"

echo "Fetching stale dossiers from wiki API..."

CURRENT_DATE=$(date '+%Y-%m-%d')

# Unset proxy variables BEFORE curl runs (otherwise they block the request)
unset NO_PROXY 2>/dev/null || true
unset no_proxy 2>/dev/null || true

# Use curl to fetch the API data (it works better than Python's urllib)
curl -s --user-agent "Mozilla/5.0" --noproxy "*" "https://wiki.lefttosolve.com/api/tasks?state=stale&offset=0&limit=100" > /tmp/api_response.json

if [ ! -f /tmp/api_response.json ]; then
    echo "Error: Failed to save API response"
    exit 1
fi

echo "Fetched $(wc -c < /tmp/api_response.json) bytes from API"

# Use standalone Python script (avoids heredoc issues with bash)
cd "$(dirname "$0")" && python3 generate_stale.py "$OUTPUT_FILE"

# Clean up temp file
rm -f /tmp/api_response.json

echo "✓ Successfully wrote stale dossier list to: $OUTPUT_FILE"
LINES=$(wc -l < "$OUTPUT_FILE")
echo "  Total lines written: $LINES"

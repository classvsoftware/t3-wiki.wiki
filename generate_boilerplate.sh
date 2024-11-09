#!/bin/bash

# Directory where the GitHub Wiki pages are located
WIKI_DIR="."

# Paths to sidebar and footer files
SIDEBAR_FILE="$WIKI_DIR/_Sidebar.md"
FOOTER_FILE="$WIKI_DIR/_Footer.md"

# Content for the footer
FOOTER_CONTENT="<!-- Footer -->\n\nCreated by Matt Frisbie\n\nContact: [matt@trackandtracetools](mailto:matt@trackandtracetools)\n\nCopyright © $(date +%Y) [Track & Trace Tools](https://trackandtrace.tools). All rights reserved."

# Clear existing sidebar content
echo "# Sidebar\n\n" > "$SIDEBAR_FILE"

# Generate sidebar links for each .md file (excluding _Sidebar.md and _Footer.md)
echo "Generating sidebar links..."
for file in "$WIKI_DIR"/*.md; do
    filename=$(basename "$file" .md)
    
    # Skip _Sidebar.md and _Footer.md
    if [[ "$filename" != "_Sidebar" && "$filename" != "_Footer"  && "$filename" != "_Sandbox" ]]; then
        # Replace hyphens with spaces in the visible text
        page_title="${filename//-/ }"
        
        # Format: * [Page Title](Page-Title)
        page_link="* [$page_title]($filename)"
        echo "$page_link" >> "$SIDEBAR_FILE"
    fi
done

# Write footer content to _Footer.md
echo "$FOOTER_CONTENT" > "$FOOTER_FILE"

echo "Sidebar and footer generated and updated in $WIKI_DIR."

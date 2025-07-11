import datetime
import os
import re

# Directory where the GitHub Wiki pages are located
WIKI_DIR = "."

# Paths to sidebar and footer files
SIDEBAR_FILE = os.path.join(WIKI_DIR, "_Sidebar.md")
FOOTER_FILE = os.path.join(WIKI_DIR, "_Footer.md")

# Base URL for the GitHub Wiki
BASE_URL = "https://github.com/classvsoftware/t3-wiki/wiki"

# Content for the footer
FOOTER_CONTENT = (
    "<!-- Footer -->\n\n"
    "Created by Matt Frisbie\n\n"
    "Contact: [matt@trackandtracetools](mailto:matt@trackandtracetools)\n\n"
    f"Copyright © {datetime.datetime.now().year} "
    "[Track & Trace Tools](https://trackandtrace.tools). All rights reserved."
)

# Desired order for top-level pages
top_level_order = [
    "Home",
    "FAQ",
    "Metrc",
    "T3-Chrome-Extension",
    "T3-API",
    "OpenTag",
]

# Header regex patterns to match headings in markdown files
header_patterns = {
    1: re.compile(r"^# (.+)"),
    2: re.compile(r"^## (.+)"),
    3: re.compile(r"^### (.+)"),
}

# Collect all .md files in the directory, excluding certain files
all_files = [
    f[:-3] for f in os.listdir(WIKI_DIR) if f.endswith(".md") and not f.startswith("_")
]

# Order files by top_level_order; append remaining files not in top_level_order
ordered_files = [file for file in top_level_order if file in all_files] + [
    file for file in all_files if file not in top_level_order
]

# Clear existing sidebar content
with open(SIDEBAR_FILE, "w") as sidebar:
    sidebar.write("# Sidebar\n\n")

print("Generating sidebar links...")

for page_name in ordered_files:
    page_title = page_name.replace("-", " ")  # Replace hyphens with spaces
    page_link = f"* [{page_title}]({BASE_URL}/{page_name})\n"

    # Append the page link to the sidebar
    with open(SIDEBAR_FILE, "a") as sidebar:
        sidebar.write(page_link)

    # Parse headers within the file and create sub-links in the sidebar
    with open(os.path.join(WIKI_DIR, f"{page_name}.md"), "r") as file:
        for line in file:
            for level, pattern in header_patterns.items():
                match = pattern.match(line)
                if match:
                    header_text = match.group(1)
                    # Convert header text to lowercase, replace spaces with hyphens, remove question marks and plus signs
                    header_link = (
                        f"{BASE_URL}/{page_name}#"
                        f"{header_text.lower().replace(' ', '-').replace('?', '').replace('+', '')}"
                    )
                    indent = "  " * level  # Indentation based on header level
                    header_entry = f"{indent}* [{header_text}]({header_link})\n"

                    # Append the header entry to the sidebar
                    with open(SIDEBAR_FILE, "a") as sidebar:
                        sidebar.write(header_entry)
                    break

# Write footer content to _Footer.md
with open(FOOTER_FILE, "w") as footer:
    footer.write(FOOTER_CONTENT)

TRACKING_PIXEL_URL_BASE = (
    "https://api.trackandtrace.tools/log/ga?page_title="  # Base URL for tracking pixel
)

# Add tracking pixel to each .md file
for file_name in os.listdir(WIKI_DIR):
    if file_name.endswith(".md") and not file_name.startswith("_"):
        file_path = os.path.join(WIKI_DIR, file_name)
        # Extract the filename without extension and replace hyphens with spaces
        generated_title = file_name[:-3].replace("-", " ")
        tracking_pixel_url = f"{TRACKING_PIXEL_URL_BASE}{generated_title}"

        with open(file_path, "r+") as file:
            content = file.read()
            if TRACKING_PIXEL_URL_BASE not in content:
                file.write(f'\n\n<img src="{tracking_pixel_url}">\n')


print(f"Sidebar, footer, and tracking pixels updated in {WIKI_DIR}.")

HR = "---"


def add_hr_above_h2(lines):
    i = 0
    result = []
    while i < len(lines):
        if re.match(r"^##\s", lines[i]):
            # Insert two lines above: a blank line and a ---
            result.append("")
            result.append(HR)
        result.append(lines[i].rstrip())
        i += 1
    return result


def collapse_duplicate_hrs(text):
    # Collapse multiple horizontal rules into one, accounting for optional blank lines
    pattern = re.compile(r"(?:\s*---\s*\n\s*){2,}", re.MULTILINE)
    return pattern.sub(f"\n\n{HR}\n\n", text)


def process_markdown_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()

    updated_lines = add_hr_above_h2(lines)
    joined = "\n".join(updated_lines).strip() + "\n"
    cleaned = collapse_duplicate_hrs(joined)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(cleaned)


for filename in os.listdir(WIKI_DIR):
    if filename.endswith(".md") and not filename.startswith("_"):
        process_markdown_file(os.path.join(WIKI_DIR, filename))

print("Horizontal rules inserted above all H2s and cleaned across all .md files.")

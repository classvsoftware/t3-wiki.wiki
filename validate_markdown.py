import os
import re
from urllib.parse import urlparse

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Match [label](link) and ![alt](image)
LINK_PATTERN = re.compile(r'(!)?\[[^\]]*\]\(([^)]+)\)')

def is_relative_path(path):
    parsed = urlparse(path)
    return not parsed.scheme and not path.startswith('#')

def file_exists(base_dir, link_target):
    if not os.path.splitext(link_target)[1]:
        link_target += '.md'
    normalized_path = os.path.normpath(os.path.join(base_dir, link_target))
    return os.path.isfile(normalized_path)

def check_file(md_path, root_dir):
    print(f"🔍 Checking: {os.path.relpath(md_path, root_dir)}")
    errors = []
    with open(md_path, encoding='utf-8') as f:
        content = f.read()

    base_dir = os.path.dirname(md_path)

    for match in LINK_PATTERN.finditer(content):
        is_image = match.group(1)
        target = match.group(2).strip()

        if not is_relative_path(target):
            print(f"    Skipping {target}")
            continue  # Skip external URLs and anchors

        # Strip hash fragment if present
        target = target.split('#', 1)[0]

        if not target:
            print(f"    Skipping {target}")
            continue  # In-page anchor like [text](#heading)

        if target.endswith('.md'):
            kind = "Image" if is_image else "Link"
            errors.append(f"{kind} must not point to a .md file: {target}")

        elif not file_exists(base_dir, target):
            kind = "Image" if is_image else "Link"
            errors.append(f"{kind} target does not exist: {target}")

        print(f"    Validated {target}")
    return errors

def walk_and_check(root):
    all_errors = {}
    for dirpath, _, filenames in os.walk(root):
        for fname in filenames:
            if fname.endswith('.md'):
                path = os.path.join(dirpath, fname)
                errs = check_file(path, root)
                if errs:
                    all_errors[path] = errs
    return all_errors

if __name__ == '__main__':
    ROOT_DIR = SCRIPT_DIR  # Adjust to your wiki root
    errors = walk_and_check(ROOT_DIR)

    if not errors:
        print("\n✅ All relative paths are valid.")
    else:
        print("\n🚨 Issues found:")
        for file, issues in errors.items():
            print(f"\n❌ {file}:")
            for issue in issues:
                print(f"  - {issue}")

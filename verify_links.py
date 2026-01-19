import os
import re

def verify_links():
    with open('index.html', 'r') as f:
        content = f.read()

    # Find the footer section to focus on
    if '<footer' in content:
        footer_content = content.split('<footer')[1]
    else:
        print("No footer found!")
        return

    # Extract hrefs
    links = re.findall(r'href=["\'](.*?)["\']', footer_content)
    
    print(f"Found {len(links)} links in footer.")
    
    for link in links:
        if link.startswith('#') or link.startswith('http') or link.startswith('mailto:'):
            continue
            
        # Remove anchor part for file check
        file_path = link.split('#')[0]
        
        if os.path.exists(file_path):
            print(f"[OK] {link} exists.")
        else:
            print(f"[FAIL] {link} NOT found!")

if __name__ == "__main__":
    verify_links()

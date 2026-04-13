import re

def extract_links(text: str):
    """
    Extract LinkedIn, GitHub and other URLs
    """

    links = {
        "linkedin": None,
        "github": None,
        "other": []
    }

    # Find all URLs
    urls = re.findall(r'(https?://[^\s|]+|www\.[^\s|]+)', text)

    for url in urls:
        clean_url = url.strip().rstrip(".,)")
        if clean_url.startswith("www."):
            clean_url = "https://" + clean_url
    
        if "linkedin.com" in clean_url:
            links["linkedin"] = clean_url

        elif "github.com" in clean_url:
            links["github"] = clean_url

        else:
            links["other"].append(clean_url)

    return links
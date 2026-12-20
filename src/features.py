import re                          # regular expressions: pattern matching in text
from urllib.parse import urlparse  # splits a URL into scheme, host, path, ...
import tldextract                  # splits a host into subdomain / domain / suffix

# Words that phishing links often use to look trustworthy
SUSPICIOUS_WORDS = ["login", "verify", "update", "secure", "account", "bank",
                    "paypal", "signin", "confirm", "password", "free", "bonus"]


def extract_features(url):
    """Turn one URL (text) into a dictionary of numbers."""
    url = str(url).strip()
    # Many URLs in the dataset have no "http://", and urlparse needs one
    full = url if "://" in url else "http://" + url
    try:
        parsed = urlparse(full)
    except ValueError:
        # Some messy URLs contain [ ] which urlparse rejects; remove them and retry
        full = full.replace("[", "").replace("]", "")
        parsed = urlparse(full)
    host = parsed.netloc.lower()
    ext = tldextract.extract(full)

    return {
        "url_length": len(url),
        "host_length": len(host),
        "path_length": len(parsed.path),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_digits": sum(c.isdigit() for c in url),
        "num_special": sum(url.count(c) for c in "@?=&%_~+"),
        "num_subdirs": parsed.path.count("/"),
        "num_subdomains": len(ext.subdomain.split(".")) if ext.subdomain else 0,
        "has_ip": 1 if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}(:\d+)?", host) else 0,
        "has_https": 1 if url.lower().startswith("https") else 0,
        "has_at": 1 if "@" in url else 0,
        "suspicious_words": sum(w in url.lower() for w in SUSPICIOUS_WORDS),
    }


# This block runs only when you run this file directly, not when another file imports it
if __name__ == "__main__":
    for u in ["google.com", "http://192.168.0.1/paypal-login/verify.php"]:
        print(u, "->", extract_features(u))



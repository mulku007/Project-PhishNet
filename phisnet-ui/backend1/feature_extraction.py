import re
from urllib.parse import urlparse

def extract_features(url):
    parsed = urlparse(url)
    domain = parsed.netloc
    path = parsed.path

    features = [
        len(url),                       # url_length
        len(domain),                    # domain_length
        len(path),                      # path_length
        url.count('.'),                 # num_dots
        url.count('-'),                 # num_hyphens
        url.count('/'),                 # num_slashes
        1 if re.match(r'\d+\.\d+\.\d+\.\d+', domain) else 0,  # has_ip
        len(domain.split('.')[-1]) if '.' in domain else 0   # tld_length
    ]

    return features

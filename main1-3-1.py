import re


def get_api_version_from_accept(accept_header: str | None) -> str | None:
    if not accept_header:
        return None

    match = re.search(r"application/vnd\.mycompany\.v(\d+)\+json", accept_header)

    if match and match.group(1) in ("1", "2"):
        return match.group(1)
    return None
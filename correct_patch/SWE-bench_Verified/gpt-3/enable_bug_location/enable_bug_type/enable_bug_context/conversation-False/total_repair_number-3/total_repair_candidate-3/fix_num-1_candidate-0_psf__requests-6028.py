def prepend_scheme_if_needed(url, new_scheme):
    """Given a URL that may or may not have a scheme, prepend the given scheme.
    Does not replace a present scheme with the one provided as an argument.

    :rtype: str
    """
    parsed = parse_url(url)
    scheme, auth, host, port, path, query, fragment = parsed
    netloc = parsed.netloc
    if not netloc:
        netloc, path = path, netloc
    if scheme is None:
        scheme = new_scheme
    if path is None:
        path = ''
    if auth:
        netloc = '@'.join([auth, netloc])
    return urlunparse((scheme, netloc, path, '', query, fragment))

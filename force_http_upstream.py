from mitmproxy import http

def request(flow: http.HTTPFlow) -> None:
    """
    Rewrite any request so mitmproxy connects upstream via HTTP port 80.
    Browser <-> mitmproxy remains as-is (HTTPS if browser used https://).
    """
    # Only act on normal HTTP(S) requests
    if flow.request.pretty_url.startswith("http"):
        # Force scheme to http and port to 80
        flow.request.scheme = "http"
        flow.request.port = 80

        # Important: adjust the Host header so upstream sees correct host[:port]
        # flow.request.host is the hostname part
        host = flow.request.host
        flow.request.headers["Host"] = host

        # If the path is absolute (proxy requests), ensure path is correct
        # mitmproxy normally handles this, but we ensure URL is reconstructed:
        # Rebuild the upstream URL:
        flow.request.url = f"http://{host}{flow.request.path}"

        # Optional: log
        flow.log.info(f"Rewritten upstream to http://{host}{flow.request.path}")

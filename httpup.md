# mitmproxy – Force HTTP Upstream (Linux)

This setup lets you **intercept HTTPS from the browser**, while **forcing plain HTTP to the upstream server**.  
It's useful for testing how apps behave with insecure transport or inspecting traffic when upstream TLS is not required.

Modern browsers enforce strict HTTPS rules like:
- **HSTS** (HTTP Strict Transport Security)
- **HTTPS upgrade**
- **Preload lists**

These prevent insecure connections even to labs.  
By trusting mitmproxy’s certificate, you bypass these restrictions safely for **testing purposes only**.

**Warning**: Never use this in production or on public networks. Only for controlled lab environments.

## Install mitmproxy
```bash
sudo apt install mitmproxy
```
## Trust mitmproxy CA

Firefox
	•	Settings → Privacy & Security → Certificates

System (Chrome/curl)
```
sudo cp ~/.mitmproxy/mitmproxy-ca-cert.pem /usr/local/share/ca-certificates/
sudo update-ca-certificates
```

## Run mitmproxy

```
mitmproxy -p 8888 -s force_http_upstream.py
```



## Set browser proxy

HTTP & HTTPS proxy: 127.0.0.1:8888






"""Local browser interface for the support toolkit."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from html import escape
from urllib.parse import parse_qs
from app import analyze

def page(ticket="", result=None, error=""):
    output = ""
    if result:
        output = '<section><h2>Analysis</h2><p><b>Categories:</b> ' + escape(", ".join(result["categories"])) + '</p><p><b>Priority:</b> ' + escape(result["priority"]) + '</p><p><b>Emails masked:</b> ' + str(result["emails_redacted"]) + '</p><h3>Processed text</h3><pre>' + escape(result["redacted_text"]) + '</pre></section>'
    return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>AI Customer Support Toolkit</title><style>
    *{box-sizing:border-box}body{font:16px system-ui;background:#eef2f7;color:#17233b;margin:0}main{max-width:780px;margin:40px auto;padding:24px}section,form{background:white;border:1px solid #d5deea;border-radius:16px;padding:24px;margin:16px 0}textarea{width:100%;min-height:160px;padding:12px;border:1px solid #8293a8;border-radius:8px;font:inherit}button{background:#2155a5;color:white;border:0;border-radius:8px;padding:12px 20px;font:inherit;cursor:pointer}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#eef2f7;padding:16px;border-radius:8px}a{color:#2155a5}.note{color:#475569}
    </style><main><h1>AI Customer Support Toolkit</h1><p class="note">v0.2 prototype · Local rule-based analysis · Synthetic tickets only</p><form method="post" action="/"><label for="ticket">Customer inquiry</label><p><textarea id="ticket" name="ticket" maxlength="10000" required>""" + escape(ticket) + """</textarea></p><button>Analyze ticket</button> <a href="/">Reset</a><p class="note">Email masking is not full anonymization. No AI model is connected.</p></form><p role="alert">""" + escape(error) + "</p>" + output + "</main></html>"

class Handler(BaseHTTPRequestHandler):
    def send_page(self, body, status=200):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        self.send_page(page("Dringend: Fehler beim Login, test@example.com"))

    def do_POST(self):
        if self.path != "/":
            self.send_error(404)
            return
        if self.headers.get("Origin") not in (None, "http://127.0.0.1:8765"):
            self.send_error(403)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 150000:
                raise ValueError("Invalid request size.")
            ticket = parse_qs(self.rfile.read(size).decode("utf-8"), keep_blank_values=True).get("ticket", [""])[0]
            if len(ticket) > 10000:
                raise ValueError("Ticket too long.")
            self.send_page(page("", analyze(ticket)))
        except ValueError:
            self.send_page(page(error="Enter a valid, non-empty ticket of up to 10,000 characters."), 400)

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 8765), Handler) as server:
        print("Open http://127.0.0.1:8765 in your browser. Ctrl+C to stop.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

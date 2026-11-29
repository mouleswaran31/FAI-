import http.server
import socketserver
import json
import urllib.parse
import os
import sys
import webbrowser

# Port configuration
PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class VacuumHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/" or parsed.path == "":
            self.path = "/index.html"
            return super().do_GET()
        elif parsed.path == "/api/ping":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok", "agent": "SimpleReflexAgent"}).encode("utf-8"))
            return
        else:
            return super().do_GET()

    def log_message(self, format, *args):
        # Custom clean logging format
        sys.stdout.write(f"[HTTP Server] {self.address_string()} - {format % args}\n")
        sys.stdout.flush()


def run_server(port=PORT):
    # Ensure UTF-8 output on Windows
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    handler = VacuumHTTPRequestHandler
    # Allow port reuse
    socketserver.TCPServer.allow_reuse_address = True
    
    try:
        with socketserver.TCPServer(("", port), handler) as httpd:
            url = f"http://localhost:{port}"
            print("=" * 65)
            print("🤖 SMART VACUUM CLEANER - PROFESSIONAL HTTP WEB SERVER")
            print("=" * 65)
            print(f"📡 Web Application running at : {url}")
            print(f"📊 Features Included:")
            print("   • Real-Time Interactive Room Grid")
            print("   • Movement Trajectory Vector Graph (Cleaner's Moment & Path)")
            print("   • Live Performance & Battery Telemetry Curves")
            print("   • Systematic Sweeping vs. Random Walk Strategy Toggle")
            print("=" * 65)
            print(f"🌐 Opening {url} in your default browser...\n")
            print("Press Ctrl+C to stop the server anytime.\n")
            
            # Automatically open browser
            webbrowser.open(url)
            httpd.serve_forever()
    except OSError as e:
        if port < 8090:
            print(f"Port {port} busy, trying port {port + 1}...")
            run_server(port + 1)
        else:
            print(f"Error starting server: {e}")
    except KeyboardInterrupt:
        print("\n[Server] Shutting down gracefully. Goodbye!")

if __name__ == "__main__":
    run_server()

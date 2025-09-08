#!/usr/bin/env python3
"""
Web Server for Paper.io Brainfuck Game
Serves the HTML GUI and provides API endpoints for running the Brainfuck interpreter
"""

import http.server
import socketserver
import os

class GameHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.getcwd(), **kwargs)
    
    def do_GET(self):
        if self.path == '/':
            self.path = '/index.html'
        
        super().do_GET()
    
    def log_message(self, format, *args):
        """Custom log format"""
        print(f"[{self.address_string()}] {format % args}")

def main():
    PORT = 8000
    
    # Check if required files exist
    required_files = ['index.html']
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print(f"Error: Missing required files: {', '.join(missing_files)}")
        return
    
    print(f"🎮 Paper.io Brainfuck Game Server")
    print(f"📁 Serving from: {os.getcwd()}")
    print(f"🌐 Server starting on port {PORT}...")
    
    try:
        with socketserver.TCPServer(("", PORT), GameHandler) as httpd:
            print(f"✅ Server running at http://localhost:{PORT}")
            print(f"🎯 Open your browser and navigate to: http://localhost:{PORT}")
            print(f"⏹️  Press Ctrl+C to stop the server")
            print("-" * 50)
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except OSError as e:
        if e.errno == 10048:  # Port already in use on Windows
            print(f"❌ Port {PORT} is already in use. Try a different port or close the other application.")
        else:
            print(f"❌ Error starting server: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()
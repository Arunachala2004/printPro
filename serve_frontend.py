#!/usr/bin/env python3
"""
Simple HTTP server to serve the PrintSmart frontend for testing.
Run this script from the frontend directory to start the server.
"""

import http.server
import socketserver
import os
from pathlib import Path

class CORSRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

def main():
    # Get the directory where this script is located
    script_dir = Path(__file__).parent
    frontend_dir = script_dir / "frontend"

    print(f"Script directory: {script_dir.absolute()}")
    print(f"Frontend directory: {frontend_dir.absolute()}")

    if not frontend_dir.exists():
        print(f"Error: Frontend directory not found: {frontend_dir}")
        return

    # Change to frontend directory
    os.chdir(frontend_dir)
    print(f"Changed working directory to: {os.getcwd()}")

    # Start server
    port = 3000
    try:
        with socketserver.TCPServer(("", port), CORSRequestHandler) as httpd:
            print(f"Frontend server running at http://localhost:{port}")
            print("Open this URL in your browser to test the PrintSmart API")
            print("Make sure the backend is running on http://localhost:8000")
            print("Press Ctrl+C to stop the server")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
    except Exception as e:
        print(f"Error starting server: {e}")

if __name__ == "__main__":
    main()
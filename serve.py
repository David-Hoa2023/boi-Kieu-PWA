#!/usr/bin/env python3
"""
Simple HTTP server for testing PWA locally with HTTPS
Run this from the truyen-kieu-pwa directory
"""

import http.server
import socketserver
import ssl
import os
import sys

PORT = 8443

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add security headers for PWA
        self.send_header('Cross-Origin-Embedder-Policy', 'require-corp')
        self.send_header('Cross-Origin-Opener-Policy', 'same-origin')
        # Add manifest MIME type
        if self.path.endswith('.json'):
            self.send_header('Content-Type', 'application/json')
        elif self.path.endswith('.js'):
            self.send_header('Content-Type', 'application/javascript')
        super().end_headers()

def main():
    # Change to the PWA directory
    pwa_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(pwa_dir)
    
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"Serving PWA at http://localhost:{PORT}")
        print(f"Current directory: {os.getcwd()}")
        print("\nFor mobile testing:")
        print("1. Find your local IP address")
        print("2. Access http://[YOUR_IP]:{PORT} from your phone")
        print("3. Both devices must be on the same network")
        print("\nPress Ctrl+C to stop the server")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

if __name__ == "__main__":
    main()
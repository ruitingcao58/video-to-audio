#!/usr/bin/env python3
"""Local dev server with COOP/COEP headers required by FFmpeg.wasm (SharedArrayBuffer)."""

import http.server

class CORSHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("Cross-Origin-Resource-Policy", "cross-origin")
        super().end_headers()

if __name__ == "__main__":
    print("Server running at http://localhost:8080")
    print("Press Ctrl+C to stop")
    http.server.HTTPServer(("", 8080), CORSHandler).serve_forever()

import http.server
import socketserver
import json
import urllib.parse
import random
from participants_data import get_participants

PORT = 3000

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        
        if parsed_path.path == '/api/winner':
            query_params = urllib.parse.parse_qs(parsed_path.query)
            city = query_params.get('city', [None])[0]
            
            if city:
                participants = get_participants(city)
                if participants:
                    winner = random.choice(participants)
                else:
                    winner = "No hay participantes"
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = {'winner': winner}
                self.wfile.write(json.dumps(response).encode('utf-8'))
            else:
                self.send_error(400, "City parameter required")
            return
            
        # Serve static files for other requests
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

    # Removed POST method as we are using a static list now

def run_server():
    # Allow address reuse
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
        print(f"Serving at port {PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
        httpd.server_close()

if __name__ == "__main__":
    run_server()

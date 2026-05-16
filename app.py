from http.server import BaseHTTPRequestHandler, HTTPServer
import socket

class PotatoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        hostname = socket.gethostname() # Aqui pegamos o nome do host para mostrar qual pod está servindo a requisição
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        message = f"Behold! A highly available Potato.\nServed by Pod: {hostname}\n"
        self.wfile.write(message.encode('utf-8'))

if __name__ == '__main__':
    server_address = ('0.0.0.0', 8080)
    httpd = HTTPServer(server_address, PotatoHandler)
    print("HA Potato server is listening on port 8080...")
    httpd.serve_forever()

# Comentário apenas para fazer merge e rodar o workflow do GitHub Actions, que irá construir a imagem e subir para o Docker Hub.
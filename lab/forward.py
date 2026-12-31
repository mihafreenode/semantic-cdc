# SPDX-License-Identifier: Apache-2.0
import socketserver,socket,select
class Tunnel(socketserver.BaseRequestHandler):
    def handle(self):
        with socket.create_connection(('app',8069),10) as app:
            peers={app:self.request,self.request:app}
            while True:
                ready,_,_=select.select(list(peers),[],[],90)
                if not ready:return
                for src in ready:
                    buf=src.recv(65536)
                    if not buf:return
                    peers[src].sendall(buf)
with socketserver.ThreadingTCPServer(('0.0.0.0',8069),Tunnel) as server:
    server.serve_forever()

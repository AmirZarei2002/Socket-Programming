"""Minimal TCP echo server: serves ONE client at a time.

Run:   python 01_echo_server.py [port]
Test:  python 01_echo_client.py   (or: nc 127.0.0.1 5000)
"""
import socket
import sys

HOST = "127.0.0.1"  # loopback: reachable only from this machine
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5000

# 1. socket(): ask the OS for an IPv4 (AF_INET) + TCP (SOCK_STREAM) socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# lets us restart the server immediately (old connections may sit in TIME_WAIT)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
# 2. bind(): claim an address + port on this machine
server.bind((HOST, PORT))
# 3. listen(): from now on the OS completes handshakes for us
server.listen()
print(f"[server] listening on {HOST}:{PORT}")

try:
    while True:
        # 4. accept(): blocks until a connection is ready, returns a NEW socket for it
        conn, addr = server.accept()
        print(f"[server] connected: {addr[0]}:{addr[1]}")
        with conn:
            while True:
                # 5. recv(): blocks until some bytes arrive (at most 1024 here)
                data = conn.recv(1024)
                if not data:  # b"" means the other side closed the connection
                    break
                print(f"[server] received {len(data)} bytes: {data!r}")
                # 6. sendall(): keep sending until every byte is handed to the OS
                conn.sendall(data.upper())
        print(f"[server] disconnected: {addr[0]}:{addr[1]}")
except KeyboardInterrupt:
    print("\n[server] shutting down")
finally:
    server.close()

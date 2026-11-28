"""Interactive TCP client for the echo server.

Run:  python 01_echo_client.py [host] [port]
Type a line and press Enter; an empty line quits.
"""
import socket
import sys

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.connect((HOST, PORT))  # the TCP three-way handshake happens inside connect()
    local_ip, local_port = sock.getsockname()[:2]
    print(f"[client] connected {local_ip}:{local_port} -> {HOST}:{PORT}")

    while True:
        try:
            line = input("> ")
        except EOFError:
            break
        if not line:
            break
        sock.sendall(line.encode("utf-8"))
        # Simplification: we assume the whole reply arrives in one recv().
        # Fine for short lines on a LAN -- see 02_stream_demo.py for why it is not guaranteed.
        reply = sock.recv(1024)
        if not reply:
            print("[client] server closed the connection")
            break
        print(f"[client] reply: {reply.decode('utf-8', errors='replace')}")

print("[client] bye")

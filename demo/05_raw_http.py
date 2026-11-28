"""Speak HTTP by hand over a plain TCP socket.

Start any web server first, e.g.:   python -m http.server 8000
Then:                               python 05_raw_http.py 127.0.0.1 8000 /
With internet access:               python 05_raw_http.py example.com 80 /
"""
import socket
import sys

host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
port = int(sys.argv[2]) if len(sys.argv) > 2 else 8000
path = sys.argv[3] if len(sys.argv) > 3 else "/"
host_header = host if port == 80 else f"{host}:{port}"

# An HTTP/1.1 request is just text: request line, headers, empty line.
request = (
    f"GET {path} HTTP/1.1\r\n"
    f"Host: {host_header}\r\n"
    "Connection: close\r\n"  # ask the server to close when done = our end-of-response marker
    "\r\n"
)

with socket.create_connection((host, port), timeout=5) as sock:
    print(">>> request (\\r\\n shown explicitly):")
    print(request.replace("\r\n", "\\r\\n\n"))
    sock.sendall(request.encode("ascii"))
    chunks = []
    while True:
        data = sock.recv(4096)
        if not data:  # server closed: the response is complete
            break
        chunks.append(data)

response = b"".join(chunks)
head, _, body = response.partition(b"\r\n\r\n")
print("<<< response head:")
print(head.decode("iso-8859-1"))
print(f"\n<<< body: {len(body)} bytes; first 160 bytes:")
print(body[:160].decode("utf-8", errors="replace"))

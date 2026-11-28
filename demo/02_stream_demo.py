"""TCP is a byte stream, not a message stream.

Terminal 1:  python 02_stream_demo.py server           (raw recv() calls)
             python 02_stream_demo.py server --lines   (newline framing)
Terminal 2:  python 02_stream_demo.py client
"""
import socket
import sys
import time

HOST, PORT = "127.0.0.1", 5001
MESSAGES = [b"hello\n", b"from\n", b"three sends\n"]


def server(use_lines):
    with socket.create_server((HOST, PORT)) as srv:
        print(f"[server] listening on {HOST}:{PORT}")
        conn, _ = srv.accept()
        with conn:
            print("[server] client connected; sleeping 2 s before reading...")
            time.sleep(2)  # let all the client's bytes pile up in the receive buffer
            if use_lines:
                reader = conn.makefile("rb")  # buffered reader on top of the socket
                for n, line in enumerate(reader, start=1):
                    print(f"[server] message #{n}: {line!r}")
                return
            calls = 0
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                calls += 1
                print(f"[server] recv() call #{calls} returned {len(data)} bytes: {data!r}")
            print(f"[server] total recv() calls with data: {calls}")


def client():
    with socket.create_connection((HOST, PORT)) as sock:
        for msg in MESSAGES:
            sock.sendall(msg)
            print(f"[client] sendall({msg!r})")
    print(f"[client] {len(MESSAGES)} sends done, connection closed")


if __name__ == "__main__":
    role = sys.argv[1] if len(sys.argv) > 1 else ""
    if role == "server":
        server(use_lines="--lines" in sys.argv)
    elif role == "client":
        client()
    else:
        print(__doc__)

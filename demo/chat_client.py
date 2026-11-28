"""Cross-platform chat client (works where nc is not installed, e.g. Windows).

Run:  python chat_client.py [host] [port]
One thread prints whatever arrives; the main thread sends what you type.
"""
import codecs
import os
import socket
import sys
import threading

# Windows: read/print Persian text even when not in a real console (IDE, Git Bash)
sys.stdin.reconfigure(encoding="utf-8", errors="replace")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def receive_loop(sock):
    # incremental decoder: a multi-byte UTF-8 character may be split across two recv() calls
    decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")
    while True:
        try:
            data = sock.recv(4096)
        except OSError:
            data = b""
        if not data:
            print("\n[client] connection closed")
            os._exit(0)  # also ends the input() in the main thread
        sys.stdout.write(decoder.decode(data))
        sys.stdout.flush()


def main():
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
    sock = socket.create_connection((host, port), timeout=5)  # fail fast if unreachable
    sock.settimeout(None)  # back to blocking mode after connecting
    local_ip, local_port = sock.getsockname()[:2]
    print(f"[client] connected {local_ip}:{local_port} -> {host}:{port}  (Ctrl+C to quit)")
    threading.Thread(target=receive_loop, args=(sock,), daemon=True).start()
    try:
        for line in sys.stdin:
            sock.sendall(line.encode("utf-8"))
    except (KeyboardInterrupt, OSError):
        pass
    try:
        sock.shutdown(socket.SHUT_RDWR)  # tell the server we are leaving
    except OSError:
        pass
    sock.close()
    print("\n[client] bye")


if __name__ == "__main__":
    main()

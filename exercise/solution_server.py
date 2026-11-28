"""EXERCISE SOLUTION -- chat server with nicknames and a /users command.

Run:      python solution_server.py                      (this machine only)
          python solution_server.py --host 0.0.0.0       (reachable from the LAN)
Clients:  python chat_client.py HOST 5000               (or: nc HOST 5000)
"""
import argparse
import socket
import sys
import threading

# Windows: print Persian text even when output is not a real console (IDE, Git Bash)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MAX_LINE = 1024  # bytes; a client may not send endless lines

clients = {}  # conn -> display name, shared by all threads
clients_lock = threading.Lock()


def send_line(conn, text):
    """Send one message, framed with a trailing newline."""
    conn.sendall((text + "\n").encode("utf-8"))


def read_line(reader):
    """Read one message. Returns None when the client is gone or misbehaves."""
    raw = reader.readline(MAX_LINE + 1)
    if not raw:  # b"": the client closed the connection
        return None
    if len(raw) > MAX_LINE:  # no newline within MAX_LINE bytes
        return None
    return raw.decode("utf-8", errors="replace").strip()


def broadcast(text, sender=None):
    """Send text to every connected client except the sender."""
    with clients_lock:
        targets = [c for c in clients if c is not sender]
    for conn in targets:  # send outside the lock: a slow client must not block the others' bookkeeping
        try:
            send_line(conn, text)
        except OSError:
            pass  # that client's own thread will notice and clean up


def handle_client(conn, addr):
    name = f"{addr[0]}:{addr[1]}"
    reader = conn.makefile("rb")  # buffered reader: lets us read line by line

    # TODO 1: ask for a nickname before registering the client
    try:
        send_line(conn, "Choose a nickname:")
        nickname = read_line(reader)
    except OSError:
        nickname = None
    if nickname is None:  # the client left before answering
        reader.close()
        conn.close()
        return
    if nickname:
        name = nickname[:20]  # keep names short

    with clients_lock:
        clients[conn] = name
        online = len(clients)
    print(f"[server] + {name} joined ({online} online)")
    send_line(conn, f"welcome, {name}! commands: /users")
    broadcast(f"* {name} joined", sender=conn)
    try:
        while True:
            text = read_line(reader)
            if text is None:
                break
            if not text:
                continue

            # TODO 2: /users -> reply to this client only
            if text == "/users":
                with clients_lock:
                    names = sorted(clients.values())
                send_line(conn, f"online ({len(names)}): " + ", ".join(names))
                continue

            # TODO 3: unknown commands
            if text.startswith("/"):
                send_line(conn, f"unknown command: {text.split()[0]}")
                continue

            print(f"[server] {name}: {text}")
            broadcast(f"[{name}] {text}", sender=conn)
    except OSError as exc:  # e.g. ConnectionResetError when a client crashes
        print(f"[server] ! {name}: {exc!r}")
    finally:
        with clients_lock:
            clients.pop(conn, None)
            online = len(clients)
        reader.close()
        conn.close()
        print(f"[server] - {name} left ({online} online)")
        broadcast(f"* {name} left")


def main():
    parser = argparse.ArgumentParser(description="TCP chat server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()

    # create_server() = socket() + SO_REUSEADDR (on POSIX) + bind() + listen()
    with socket.create_server((args.host, args.port)) as server:
        print(f"[server] chat server listening on {args.host}:{args.port}")
        try:
            while True:
                conn, addr = server.accept()
                threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
        except KeyboardInterrupt:
            print("\n[server] shutting down")


if __name__ == "__main__":
    main()

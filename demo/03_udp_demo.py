"""UDP: no connection, message boundaries kept, no delivery guarantee.

Terminal 1:  python 03_udp_demo.py receiver
Terminal 2:  python 03_udp_demo.py sender
Try the sender WITHOUT a receiver too -- what happens?
"""
import socket
import sys

HOST, PORT = "127.0.0.1", 5002
MESSAGES = [b"hello", b"from", b"three datagrams"]


def receiver():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind((HOST, PORT))  # no listen(), no accept(): there is no connection
        sock.settimeout(0.5)     # short timeout keeps Ctrl+C responsive on Windows
        print(f"[receiver] waiting for datagrams on {HOST}:{PORT} (Ctrl+C to stop)")
        try:
            while True:
                try:
                    data, addr = sock.recvfrom(2048)
                except socket.timeout:
                    continue
                print(f"[receiver] datagram from {addr[0]}:{addr[1]}: {data!r}")
        except KeyboardInterrupt:
            print("\n[receiver] stopped")


def sender():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        for msg in MESSAGES:
            sock.sendto(msg, (HOST, PORT))  # each call = one datagram
            print(f"[sender] sendto({msg!r})")
    print("[sender] done -- no handshake, no confirmation")


if __name__ == "__main__":
    role = sys.argv[1] if len(sys.argv) > 1 else ""
    if role == "receiver":
        receiver()
    elif role == "sender":
        sender()
    else:
        print(__doc__)

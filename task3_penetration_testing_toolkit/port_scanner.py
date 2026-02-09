import socket

def port_scanner(target, ports):
    print(f"\n[+] Scanning target: {target}\n")

    for port in ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((target, port))

            if result == 0:
                print(f"[OPEN] Port {port}")
            sock.close()

        except Exception:
            print(f"[ERROR] Could not scan port {port}")

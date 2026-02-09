from port_scanner import port_scanner
from brute_forcer import brute_force
2
def main():
    print("=== Penetration Testing Toolkit ===")
    print("1. Port Scanner")
    print("2. Brute Force (Demo)")
    choice = input("Select an option (1/2): ")

    if choice == "1":
        target = input("Enter target IP or domain: ")
        ports = [21, 22, 80, 443]
        port_scanner(target, ports)

    elif choice == "2":
        username = input("Enter username: ")
        passwords = ["123456", "password", "admin", "admin123"]
        brute_force(username, passwords)

    else:
        print("❌ Invalid choice")

if __name__ == "__main__":
    main()

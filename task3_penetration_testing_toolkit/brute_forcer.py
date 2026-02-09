def brute_force(username, password_list):
    print("\n[+] Starting brute force simulation...\n")

    correct_password = "admin123"  # demo password

    for password in password_list:
        print(f"Trying password: {password}")
        if password == correct_password:
            print(f"\n[SUCCESS] Password found: {password}")
            return

    print("\n[-] Password not found in the list.")

import socket

# -------------------------------
# PORT SCANNER MODULE
# -------------------------------
def port_scanner():
    target = input("Enter target IP or domain: ")
    print(f"\nScanning target: {target}\n")

    try:
        for port in range(1, 1025):  # scan first 1024 ports
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            socket.setdefaulttimeout(0.5)

            result = s.connect_ex((target, port))
            if result == 0:
                print(f"[+] Port {port} is OPEN")
            s.close()

    except Exception as e:
        print("Error:", e)


# -------------------------------
# BRUTE FORCE MODULE (Simple)
# -------------------------------
def brute_force():
    correct_password = "admin123"  # example password

    print("\nStarting Brute Force Attack...\n")

    password_list = ["1234", "admin", "password", "admin123", "test"]

    for password in password_list:
        print(f"Trying password: {password}")
        
        if password == correct_password:
            print(f"\n[+] Password Found: {password}")
            break
    else:
        print("\n[-] Password not found")


# -------------------------------
# MAIN TOOLKIT MENU
# -------------------------------
def main():
    while True:
        print("\n====== Penetration Testing Toolkit ======")
        print("1. Port Scanner")
        print("2. Brute Force Tool")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            port_scanner()
        elif choice == "2":
            brute_force()
        elif choice == "3":
            print("Exiting Toolkit...")
            break
        else:
            print("Invalid choice. Try again.")


# Run program
if __name__ == "__main__":
    main()
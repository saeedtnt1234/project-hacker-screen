#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import time
import random
import sys
import threading
import webbrowser
from getpass import getpass

class HackerTerminal:
    def __init__(self):
        self.hacker_password = "saeedtnt"
        self.logged_in = False
        self.session_ip = ".".join(str(random.randint(1, 255)) for _ in range(4))
        self.session_id = random.randint(100000, 999999)

        self.targets = {
            "1": "National Bank Website",
            "2": "Government Server",
            "3": "Oil Company Network",
            "4": "Security System",
            "5": "Classified Database"
        }

        self.colors = {
            'green': '\033[92m',
            'red': '\033[91m',
            'blue': '\033[94m',
            'yellow': '\033[93m',
            'cyan': '\033[96m',
            'purple': '\033[95m',
            'reset': '\033[0m'
        }

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def type_effect(self, text, speed=0.03):
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(speed)
        print()

    def matrix_rain(self):
        try:
            chars = "01"
            columns = os.get_terminal_size().columns
            lines = os.get_terminal_size().lines
            positions = [0] * columns

            for i in range(columns):
                positions[i] = random.randint(-lines, 0)

            self.clear_screen()
            print(f"{self.colors['green']}Activating Matrix Simulation... (Press Ctrl+C to exit){self.colors['reset']}")
            time.sleep(2)

            while True:
                for i in range(columns):
                    if positions[i] > lines:
                        positions[i] = 0
                    else:
                        positions[i] += 1

                matrix_text = ""
                for y in range(lines):
                    for x in range(columns):
                        if 0 <= positions[x] - y < 10 and positions[x] > 0:
                            matrix_text += random.choice(chars)
                        else:
                            matrix_text += " "
                    matrix_text += "\n"

                self.clear_screen()
                print(matrix_text)
                time.sleep(0.1)

        except KeyboardInterrupt:
            return

    def login(self):
        self.clear_screen()
        print(f"{self.colors['green']}╔══════════════════════════════════════════╗")
        print(f"║            HACKER TERMINAL v3.0          ║")
        print(f"║          FOR SIMULATION PURPOSES         ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")
        print()

        password = getpass(f"{self.colors['yellow']}Enter Access Password: {self.colors['reset']}")

        if password == self.hacker_password:
            self.logged_in = True
            print(f"{self.colors['green']}✓ Authentication successful!{self.colors['reset']}")
            print(f"{self.colors['blue']}Session ID: {self.session_id}{self.colors['reset']}")
            print(f"{self.colors['blue']}IP Address: {self.session_ip}{self.colors['reset']}")
            time.sleep(2)
            return True
        else:
            print(f"{self.colors['red']}✗ Access denied! Incorrect password.{self.colors['reset']}")
            time.sleep(2)
            return False

    def show_menu(self):
        self.clear_screen()
        print(f"{self.colors['cyan']}╔══════════════════════════════════════════╗")
        print(f"║               MAIN MENU                   ║")
        print(f"╠══════════════════════════════════════════╣")
        print(f"║  {self.colors['yellow']}1.{self.colors['cyan']}  Website Attack Simulation            ║")
        print(f"║  {self.colors['yellow']}2.{self.colors['cyan']}  Matrix Simulation                    ║")
        print(f"║  {self.colors['yellow']}3.{self.colors['cyan']}  Vulnerability Scanner                ║")
        print(f"║  {self.colors['yellow']}4.{self.colors['cyan']}  Password Cracking                    ║")
        print(f"║  {self.colors['yellow']}5.{self.colors['cyan']}  DDoS Attack Simulation               ║")
        print(f"║  {self.colors['yellow']}6.{self.colors['cyan']}  Malware Deployment                   ║")
        print(f"║  {self.colors['yellow']}7.{self.colors['cyan']}  Network Mapping                      ║")
        print(f"║  {self.colors['yellow']}8.{self.colors['cyan']}  Firewall Bypass                      ║")
        print(f"║  {self.colors['yellow']}9.{self.colors['cyan']}  Data Exfiltration                    ║")
        print(f"║  {self.colors['yellow']}10.{self.colors['cyan']} Anonymous Browsing                   ║")
        print(f"║  {self.colors['yellow']}0.{self.colors['cyan']}  Exit Terminal                        ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")

        choice = input(f"\n{self.colors['yellow']}Select an option (0-10): {self.colors['reset']}")
        return choice

    def attack_website(self):
        self.clear_screen()
        print(f"{self.colors['red']}╔══════════════════════════════════════════╗")
        print(f"║           WEBSITE ATTACK SIMULATION      ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")
        print()

        print(f"{self.colors['yellow']}Available targets:{self.colors['reset']}")
        for key, value in self.targets.items():
            print(f"{key}. {value}")

        target = input(f"\n{self.colors['yellow']}Select target (1-5): {self.colors['reset']}")

        if target in self.targets:
            target_name = self.targets[target]
            print(f"\n{self.colors['red']}Initiating attack on {target_name}...{self.colors['reset']}")
            time.sleep(1)

            # شبیه سازی فرآیند حمله
            steps = [
                "Scanning for open ports...",
                "Identifying vulnerabilities...",
                "Bypassing firewall...",
                "Injecting SQL payload...",
                "Exploiting XSS vulnerability...",
                "Gaining root access...",
                "Extracting sensitive data...",
                "Covering tracks..."
            ]

            for step in steps:
                print(f"{self.colors['green']}[+] {step}{self.colors['reset']}")
                time.sleep(random.uniform(0.5, 2))

            print(f"\n{self.colors['red']}✓ Successfully compromised {target_name}!{self.colors['reset']}")
            print(f"{self.colors['purple']}Data extracted: {random.randint(100, 5000)} files{self.colors['reset']}")
        else:
            print(f"{self.colors['red']}Invalid target selection!{self.colors['reset']}")

        input(f"\n{self.colors['yellow']}Press Enter to continue...{self.colors['reset']}")

    def vulnerability_scan(self):
        self.clear_screen()
        print(f"{self.colors['blue']}╔══════════════════════════════════════════╗")
        print(f"║           VULNERABILITY SCANNER          ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")
        print()

        target = input(f"{self.colors['yellow']}Enter target IP or URL: {self.colors['reset']}")

        print(f"\n{self.colors['green']}Scanning {target} for vulnerabilities...{self.colors['reset']}")
        time.sleep(1)

        # شبیه سازی فرآیند اسکن
        vulnerabilities = [
            "SQL Injection vulnerability detected",
            "Cross-Site Scripting (XSS) vulnerability found",
            "Outdated software version identified",
            "Weak encryption implementation detected",
            "Privilege escalation possibility found",
            "Remote code execution vulnerability detected",
            "CSRF protection missing",
            "Sensitive data exposure detected"
        ]

        for i in range(random.randint(3, 6)):
            vuln = random.choice(vulnerabilities)
            print(f"{self.colors['red']}[!] {vuln}{self.colors['reset']}")
            time.sleep(random.uniform(0.3, 1.5))

        print(f"\n{self.colors['green']}Scan completed. Found {random.randint(3, 8)} vulnerabilities.{self.colors['reset']}")
        input(f"\n{self.colors['yellow']}Press Enter to continue...{self.colors['reset']}")

    def password_cracking(self):
        self.clear_screen()
        print(f"{self.colors['blue']}╔══════════════════════════════════════════╗")
        print(f"║           PASSWORD CRACKING             ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")
        print()

        target = input(f"{self.colors['yellow']}Enter target username: {self.colors['reset']}")

        print(f"\n{self.colors['green']}Cracking password for {target}...{self.colors['reset']}")
        time.sleep(1)

        # شبیه سازی کرک کردن پسورد
        passwords = [
            "password123", "admin", "123456", "qwerty", "letmein",
            "welcome", "monkey", "password", "abc123", "password1"
        ]

        attempts = random.randint(5, 15)
        for i in range(attempts):
            password_attempt = random.choice(passwords)
            print(f"{self.colors['red']}Trying password: {password_attempt}{self.colors['reset']}")
            time.sleep(random.uniform(0.1, 0.5))

        cracked_password = random.choice(passwords)
        print(f"\n{self.colors['green']}✓ Password cracked: {cracked_password}{self.colors['reset']}")
        input(f"\n{self.colors['yellow']}Press Enter to continue...{self.colors['reset']}")

    def ddos_attack(self):
        self.clear_screen()
        print(f"{self.colors['red']}╔══════════════════════════════════════════╗")
        print(f"║           DDoS ATTACK SIMULATION        ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")
        print()

        target = input(f"{self.colors['yellow']}Enter target IP: {self.colors['reset']}")

        print(f"\n{self.colors['red']}Initiating DDoS attack on {target}...{self.colors['reset']}")
        time.sleep(1)

        # شبیه سازی حمله DDoS
        print(f"{self.colors['green']}Mobilizing botnet of {random.randint(1000, 5000)} devices...{self.colors['reset']}")
        time.sleep(1)

        for i in range(1, 101):
            print(f"{self.colors['red']}Sending packets: {i}% completed{self.colors['reset']}", end='\r')
            time.sleep(0.05)

        print(f"\n{self.colors['green']}✓ Target {target} is down!{self.colors['reset']}")
        print(f"{self.colors['purple']}Total packets sent: {random.randint(100000, 500000)}{self.colors['reset']}")
        input(f"\n{self.colors['yellow']}Press Enter to continue...{self.colors['reset']}")

    def malware_simulation(self):
        self.clear_screen()
        print(f"{self.colors['red']}╔══════════════════════════════════════════╗")
        print(f"║           MALWARE DEPLOYMENT           ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")
        print()

        print(f"{self.colors['yellow']}Select malware type:{self.colors['reset']}")
        print("1. Trojan")
        print("2. Ransomware")
        print("3. Keylogger")
        print("4. Backdoor")
        print("5. Rootkit")

        choice = input(f"\n{self.colors['yellow']}Select option (1-5): {self.colors['reset']}")

        malware_types = {
            "1": "Trojan",
            "2": "Ransomware",
            "3": "Keylogger",
            "4": "Backdoor",
            "5": "Rootkit"
        }

        if choice in malware_types:
            malware = malware_types[choice]
            print(f"\n{self.colors['red']}Deploying {malware}...{self.colors['reset']}")
            time.sleep(1)

            # شبیه سازی نصب بدافزار
            steps = [
                "Bypassing antivirus...",
                "Injecting into system process...",
                "Establishing persistence...",
                "Connecting to command server...",
                "Executing payload...",
                "Encrypting communications..."
            ]

            for step in steps:
                print(f"{self.colors['green']}[+] {step}{self.colors['reset']}")
                time.sleep(1)

            print(f"\n{self.colors['green']}✓ {malware} successfully deployed!{self.colors['reset']}")
        else:
            print(f"{self.colors['red']}Invalid selection!{self.colors['reset']}")

        input(f"\n{self.colors['yellow']}Press Enter to continue...{self.colors['reset']}")

    def network_mapping(self):
        self.clear_screen()
        print(f"{self.colors['blue']}╔══════════════════════════════════════════╗")
        print(f"║           NETWORK MAPPING              ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")
        print()

        target = input(f"{self.colors['yellow']}Enter network range (e.g., 192.168.1.0/24): {self.colors['reset']}")

        print(f"\n{self.colors['green']}Mapping network {target}...{self.colors['reset']}")
        time.sleep(1)

        # شبیه سازی نقشه‌برداری شبکه
        devices = [
            "Router",
            "Server",
            "Workstation",
            "Printer",
            "IP Camera",
            "Network Attached Storage",
            "VoIP Phone"
        ]

        print(f"{self.colors['cyan']}Discovered devices:{self.colors['reset']}")
        for i in range(random.randint(5, 15)):
            ip = ".".join(str(random.randint(1, 255)) for _ in range(4))
            device = random.choice(devices)
            print(f"{self.colors['green']}[+] {ip} - {device}{self.colors['reset']}")
            time.sleep(0.2)

        print(f"\n{self.colors['green']}Network mapping completed!{self.colors['reset']}")
        input(f"\n{self.colors['yellow']}Press Enter to continue...{self.colors['reset']}")

    def firewall_bypass(self):
        self.clear_screen()
        print(f"{self.colors['purple']}╔══════════════════════════════════════════╗")
        print(f"║           FIREWALL BYPASS              ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")
        print()

        target = input(f"{self.colors['yellow']}Enter target firewall IP: {self.colors['reset']}")

        print(f"\n{self.colors['green']}Analyzing firewall {target}...{self.colors['reset']}")
        time.sleep(1)

        # شبیه سازی دور زدن فایروال
        techniques = [
            "Port knocking sequence initiated",
            "Fragmented packet attack",
            "HTTP tunneling established",
            "DNS tunneling attempted",
            "ICMP covert channel created",
            "Firewall rule manipulation"
        ]

        for technique in techniques:
            print(f"{self.colors['green']}[+] {technique}{self.colors['reset']}")
            time.sleep(1)

        print(f"\n{self.colors['green']}✓ Firewall bypass successful!{self.colors['reset']}")
        input(f"\n{self.colors['yellow']}Press Enter to continue...{self.colors['reset']}")

    def data_exfiltration(self):
        self.clear_screen()
        print(f"{self.colors['red']}╔══════════════════════════════════════════╗")
        print(f"║           DATA EXFILTRATION            ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")
        print()

        target = input(f"{self.colors['yellow']}Enter target system: {self.colors['reset']}")

        print(f"\n{self.colors['green']}Exfiltrating data from {target}...{self.colors['reset']}")
        time.sleep(1)

        # شبیه سازی استخراج داده
        file_types = [
            "PDF documents",
            "Word documents",
            "Excel spreadsheets",
            "Database backups",
            "Source code files",
            "Configuration files",
            "Email archives"
        ]

        total_files = random.randint(50, 500)
        print(f"{self.colors['cyan']}Found {total_files} files for exfiltration{self.colors['reset']}")

        for i in range(1, 101):
            print(f"{self.colors['red']}Exfiltrating: {i}% completed{self.colors['reset']}", end='\r')
            time.sleep(0.05)

        print(f"\n{self.colors['green']}✓ Data exfiltration completed!{self.colors['reset']}")
        print(f"{self.colors['purple']}Transferred {total_files} files ({random.randint(100, 2000)} MB){self.colors['reset']}")
        input(f"\n{self.colors['yellow']}Press Enter to continue...{self.colors['reset']}")

    def anonymous_browsing(self):
        self.clear_screen()
        print(f"{self.colors['blue']}╔══════════════════════════════════════════╗")
        print(f"║           ANONYMOUS BROWSING           ║")
        print(f"╚══════════════════════════════════════════╝{self.colors['reset']}")
        print()

        print(f"{self.colors['green']}Initializing TOR connection...{self.colors['reset']}")
        time.sleep(1)

        # شبیه سازی اتصال ناشناس
        steps = [
            "Connecting to entry node...",
            "Establishing encrypted circuit...",
            "Routing through middle node...",
            "Connecting to exit node...",
            "Masking IP address...",
            "Clearing browser fingerprints..."
        ]

        for step in steps:
            print(f"{self.colors['green']}[+] {step}{self.colors['reset']}")
            time.sleep(1)

        print(f"\n{self.colors['green']}✓ Anonymous browsing enabled!{self.colors['reset']}")
        print(f"{self.colors['cyan']}Your IP appears as: {'.'.join(str(random.randint(1, 255)) for _ in range(4))}{self.colors['reset']}")

        # باز کردن مرورگر اگر کاربر بخواهد
        open_web = input(f"\n{self.colors['yellow']}Open browser to test? (y/n): {self.colors['reset']}")
        if open_web.lower() == 'y':
            webbrowser.open("https://www.duckduckgo.com")

        input(f"\n{self.colors['yellow']}Press Enter to continue...{self.colors['reset']}")

    def run(self):
        if not self.login():
            return

        while True:
            choice = self.show_menu()

            if choice == "1":
                self.attack_website()
            elif choice == "2":
                self.matrix_rain()
            elif choice == "3":
                self.vulnerability_scan()
            elif choice == "4":
                self.password_cracking()
            elif choice == "5":
                self.ddos_attack()
            elif choice == "6":
                self.malware_simulation()
            elif choice == "7":
                self.network_mapping()
            elif choice == "8":
                self.firewall_bypass()
            elif choice == "9":
                self.data_exfiltration()
            elif choice == "10":
                self.anonymous_browsing()
            elif choice == "0":
                print(f"\n{self.colors['green']}Terminating session...{self.colors['reset']}")
                print(f"{self.colors['blue']}Session ID: {self.session_id} ended{self.colors['reset']}")
                time.sleep(2)
                break
            else:
                print(f"{self.colors['red']}Invalid option! Please select a number between 0-10.{self.colors['reset']}")
                time.sleep(1)

if __name__ == "__main__":
    simulator = HackerTerminal()
    simulator.run()

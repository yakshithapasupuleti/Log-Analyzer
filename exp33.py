import re
from collections import Counter, defaultdict
import time

class LogAnalyzer:

    def __init__(self):
        self.ip_counter = Counter()
        self.ip_requests = defaultdict(int)

    def parse_logs(self, file):
        try:
            with open(file, "r") as f:
                for line in f:
                    ip = self.extract_ip(line)
                    if ip:
                        self.ip_counter[ip] += 1
                        self.ip_requests[ip] += 1
        except FileNotFoundError:
            print("Log file not found")

    def extract_ip(self, line):
        match = re.search(r'\b\d{1,3}(?:\.\d{1,3}){3}\b', line)
        return match.group() if match else None

    def top_k_ips(self, k):
        print(f"\nTop {k} Frequent IPs:")
        for ip, count in self.ip_counter.most_common(k):
            print(ip, "->", count, "requests")

    def detect_anomalies(self, threshold=5):
        print("\nAnomalous IPs (Too many requests):")
        found = False
        for ip, count in self.ip_requests.items():
            if count > threshold:
                print(ip, "->", count, "requests")
                found = True
        if not found:
            print("No anomalies detected")

    def stream_logs(self, file):
        print("\nReal-time Log Streaming Started...\n")

        try:
            with open(file, "r") as f:
                for line in f:
                    ip = self.extract_ip(line)
                    if ip:
                        self.ip_counter[ip] += 1
                        self.ip_requests[ip] += 1
                        print("New Log:", line.strip())
                        time.sleep(1)
        except FileNotFoundError:
            print("Log file not found")


analyzer = LogAnalyzer()

log_file = input("Enter log file name: ")
analyzer.parse_logs(log_file)

while True:

    print("\n1. Top K Frequent IPs")
    print("2. Detect Anomalies")
    print("3. Real-time Log Stream")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        k = int(input("Enter K: "))
        analyzer.top_k_ips(k)

    elif choice == "2":
        analyzer.detect_anomalies()

    elif choice == "3":
        analyzer.stream_logs(log_file)

    elif choice == "4":
        print("Exiting Log Analyzer")
        break

    else:
        print("Invalid choice")
def read_logs():
    """Read all lines from the log file."""
    with open("sample.log", "r") as file:
        logs = file.readlines()

    return logs


def count_failed_logins(logs):
    """Count failed login attempts for each IP address."""
    failed_ips = {}

    for line in logs:

        if "login failed" in line.lower():

            ip = line.split("IP: ")[1].strip()

            if ip in failed_ips:
                failed_ips[ip] += 1
            else:
                failed_ips[ip] = 1

    return failed_ips


def detect_brute_force(failed_ips):
    """Display possible brute-force attacks."""

    print("\n===== Brute Force Detection =====\n")

    for ip, count in failed_ips.items():

        if count >= 3:
            print(f"🚨 ALERT: Possible brute-force attack from {ip}")


def write_report(failed_ips):
    """Generate a security report."""

    with open("security_report.txt", "w") as report:

        report.write("===== Security Report =====\n\n")

        report.write("Failed Login Summary\n")

        for ip, count in failed_ips.items():
            report.write(f"{ip} -> {count} failed login(s)\n")

        report.write("\nPossible Brute Force Attacks\n")

        for ip, count in failed_ips.items():
            if count >= 3:
                report.write(f"{ip}\n")


def main():

    logs = read_logs()

    failed_ips = count_failed_logins(logs)

    print("\n===== Failed Login Report =====\n")

    for ip, count in failed_ips.items():
        print(f"{ip} → {count} failed login(s)")

    detect_brute_force(failed_ips)

    write_report(failed_ips)


if __name__ == "__main__":
    main()
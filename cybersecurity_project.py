import subprocess
import socket
import platform
import dns.resolver

def get_ip(domain):
    try:
        return socket.gethostbyname(domain)
    except:
        return "Unable to resolve IP address"

def ping_test(domain, count=4, size=64):
    system = platform.system().lower()

    if system == "windows":
        command = ["ping", "-n", str(count), "-l", str(size), domain]
    else:
        command = ["ping", "-c", str(count), "-s", str(size), domain]

    try:
        result = subprocess.run(command, capture_output=True, text=True)
        return result.stdout
    except:
        return "Ping failed"

def nslookup(domain):
    try:
        result = subprocess.run(["nslookup", domain],
                                capture_output=True, text=True)
        return result.stdout
    except:
        return "NSLookup failed"

def dns_records(domain):
    records = {}

    try:
        records["A"] = [r.to_text() for r in dns.resolver.resolve(domain, "A")]
    except:
        records["A"] = "Not Found"

    try:
        records["MX"] = [r.exchange.to_text() for r in dns.resolver.resolve(domain, "MX")]
    except:
        records["MX"] = "Not Found"

    try:
        records["NS"] = [r.to_text() for r in dns.resolver.resolve(domain, "NS")]
    except:
        records["NS"] = "Not Found"

    return records

def whois_lookup(domain):
    try:
        result = subprocess.run(["whois", domain],
                                capture_output=True, text=True)
        return result.stdout
    except:
        return "WHOIS lookup failed"

def main():
    print("=== Website Information & Network Recon Tool ===")
    domain = input("Enter domain (without https://): ")

    print("\n[+] IP Address:")
    print(get_ip(domain))

    print("\n[+] Ping Test (4 packets, 64 bytes):")
    print(ping_test(domain, 4, 64))

    print("\n[+] Ping Test (10 packets, 128 bytes):")
    print(ping_test(domain, 10, 128))

    print("\n[+] NSLookup:")
    print(nslookup(domain))

    print("\n[+] DNS Records:")
    print(dns_records(domain))

    print("\n[+] WHOIS Information (Public Data Only):")
    print(whois_lookup(domain))

if __name__ == "__main__":
    main()

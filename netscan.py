import argparse
import getpass
import ipaddress
import socket
import sys

TIMEOUT = 0.01

def get_argument():
   parser = argparse.ArgumentParser(description="Scan a given subnet for network devices")
   parser.add_argument(
       "subnet", 
       help="subnet to scan in CIDR notation (e.g. 192.168.10.0/24 or 192.168.10.1/32). For a single host, use its IP address alone or with /32. Addresses with host bits set, such as 192.168.10.5/24, are rejected.",
       type=ipaddress.IPv4Network
    )
   return parser.parse_args().subnet

def get_credentials():
   username = input("enter username used to log into network devices: ")
   password = getpass.getpass("enter password used to log into network devices: ")
   return (username, password)

def scan_hosts(subnet):
    for host in list(subnet.hosts()):
        check_reachability_on_port_22(host)

def check_reachability_on_port_22(ip):
    try:
        with socket.create_connection((f"{str(ip)}", 22), timeout=TIMEOUT) as sock:
            print(f"{ip}: reachable on port 22")
    except Exception as e:
        print(f"{ip}: {e}")

def main():
   subnet = get_argument()
   scan_hosts(subnet)


if __name__ == "__main__":
    try:
       main()
    except KeyboardInterrupt:
        print("\nnetscan terminated")
        sys.exit(130)



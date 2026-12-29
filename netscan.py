import argparse
import ipaddress

def get_arguments():
   parser = argparse.ArgumentParser(description="Scan a given subnet for network devices")
   parser.add_argument("ip", help="host or subnet you wish to scan (e.g. 192.168.0.1 or 192.168.10.0/24)", type=ipaddress.ip_interface)
   return parser.parse_args()

def main():
   args = get_arguments()
   print(args.ip)

if __name__ == "__main__":
    main()



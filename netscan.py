import argparse
import ipaddress

def get_arguments():
   parser = argparse.ArgumentParser(description="Scan a given subnet for network devices")
   parser.add_argument("subnet", help="subnet you wish to scan (e.g. 192.168.10.0/24)", type=ipaddress.ip_interface)
   return parser.parse_args()

def main():
   args = get_arguments()
   print(type(args.subnet))

main()



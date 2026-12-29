# netscan

A read-only network discovery tool for Cisco IOS devices. Give it a management
subnet, and it finds the devices that answer on SSH, logs in to each one, and
writes what it learns to a CSV file.

> **Status:** early development. The features described here are planned and
> don't work yet.

## Output

One CSV file with one row per device:

| Column     | Description                |
|------------|----------------------------|
| `hostname` | Device hostname            |
| `ip`       | Management IP address      |
| `platform` | Operating system platform  |
| `model`    | Hardware model             |
| `serial`   | Serial number              |
| `version`  | Software version           |

## Usage

```bash
netscan.py [-h] subnet
```

`subnet`: subnet to scan in CIDR notation (e.g. 192.168.10.0/24 or 192.168.10.1/32). For a single host, use its IP address alone or with /32. Addresses with host bits set, such as 192.168.10.5/24, are rejected.

Example:

```bash
# Linux and macOS
python3 netscan.py 192.168.10.0/24

# Windows
python netscan.py 192.168.10.0/24
```
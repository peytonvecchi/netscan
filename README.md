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

TODO: add once the first milestone runs.
# Python Security Scripts

Small Python scripts I wrote while learning cybersecurity and automation.

## Scripts

| Folder | What it does |
|---|---|
| `01-file-renamer` | Automatically renames all `.txt` files in a folder using the `os` module |
| `02-http-requests` | Sends an HTTP GET request to a website and retrieves the response using `requests` |
| `03-password-generator` | Generates passwords (two files) |
| `04-port-scanner` | Basic port scanner built with Python sockets that checks whether ports on a target are open or closed |
| `05-log-parser` | Parses a server log using `re` and file handling: extracts IP addresses, HTTP methods, URLs and status codes, and identifies failed requests |

## Requirements

- Python 3
- `requests` library (for script 02): `pip install requests`

## Usage

Open the folder of the script you want and run it, for example:

    python client.py

## Disclaimer

The port scanner is for learning only. Use it only on systems you own or have written permission to test.

## Author

Your HIMANI CHANDEL | [LinkedIn](https://www.linkedin.com/in/himani-chandel-800491390?utm_source=share_via&utm_content=profile&utm_medium=member_android) | [GitHub](https://github.com/himanichandel03-hunter)
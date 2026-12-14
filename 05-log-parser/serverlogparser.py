
import re

# Open the server log file in read mode
file = open("server.log", "r")

# Regular expression pattern
pattern = r'(\d+\.\d+\.\d+\.\d+).*?"(GET|POST|PUT|DELETE) (.*?) HTTP.*?" (\d{3})'

# Read the file line by line
for line in file:

    match = re.search(pattern, line)

    if match:
        ip = match.group(1)
        method = match.group(2)
        url = match.group(3)
        status = match.group(4)

        print("IP Address:", ip)
        print("HTTP Method:", method)
        print("Requested URL:", url)
        print("Status Code:", status)

        # Identify failed requests
        if status.startswith("4") or status.startswith("5"):
            print("Alert: Failed Request Detected!")

        print("---------------------------")

# Close the file
file.close()

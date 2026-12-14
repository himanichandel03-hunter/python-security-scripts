
import socket

# Create TCP client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect(("127.0.0.1", 5000))

print("Connected to server!")

# Take scanning details from user
target = input("Enter target IP: ")
start_port = input("Enter starting port: ")
end_port = input("Enter ending port: ")

# Combine details into one message
message = f"{target},{start_port},{end_port}"

# Send details to server
client.sendall(message.encode())

# Receive scanning results
response = b""

while True:
    chunk = client.recv(4096)

    if not chunk:
        break

    response += chunk

# Display results
print("\n===== PORT SCAN RESULTS =====")
print(response.decode())

# Close client socket
client.close()

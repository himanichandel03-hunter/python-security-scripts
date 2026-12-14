
import socket

# Create TCP server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind server to localhost and port 5000
server.bind(("127.0.0.1", 5000))

# Listen for client connections
server.listen(1)

print("Server is waiting for client...")

# Accept client connection
conn, addr = server.accept()

print("Client connected:", addr)

# Receive scanning details
data = conn.recv(1024).decode()

# Separate received values
target, start_port, end_port = data.split(",")

# Convert port numbers into integers
start_port = int(start_port)
end_port = int(end_port)

print("Target IP:", target)
print("Starting Port:", start_port)
print("Ending Port:", end_port)

# Start port scanning
results = ""

for port in range(start_port, end_port + 1):

    # Create scanning socket
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Set timeout
    s.settimeout(1)

    # Attempt TCP connection
    result = s.connect_ex((target, port))

    if result == 0:
        results += f"Port {port}: OPEN\n"
    else:
        results += f"Port {port}: NOT OPEN\n"

    # Close scanning socket
    s.close()

# Send results to client
conn.sendall(results.encode())

print("Scanning completed!")

# Close connections
conn.close()
server.close()

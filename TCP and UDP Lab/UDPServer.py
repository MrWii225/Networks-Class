# Zachary Smith
# Lab 1 - UDP Server, CSC 4303

# Create
from socket import * # allows us to use sockets 

serverPort = 3409 # sets the server to listen on port 3409, the last 4 of my SID 

# AF_INET -> Using IPv4, SOCK_DGRAM -> Using UDP
serverSocket = socket(AF_INET, SOCK_DGRAM)


# Bind
serverSocket.bind(('', serverPort)) # assigns the server's socket to a specific port, doesn't specify an IP 

# Listen
print("The server is ready to receive")
while True: # enter a while True to keep listening until process ends
    # Receive
    message, clientAddress = serverSocket.recvfrom(2048) # receives the message from the client as well as the return address with a buffer of 2048 bytes

    # Prepare Packet
    modifiedMessage = message.decode().upper() # decodes the message back to a string and then capitalizes the letters
    # Send
    serverSocket.sendto(modifiedMessage.encode(), clientAddress) # sends the message back to the client using the return address and encodes the message back to bytes

# Close
serverSocket.close(); 
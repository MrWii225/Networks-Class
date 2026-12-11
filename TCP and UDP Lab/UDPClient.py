# Zachary Smith
# Lab 1 - UDP Client, CSC 4303

# Create
from socket import * # allows us to create sockets in the program

serverName = 'localhost' # provide an IP Address, localhost is the local machine
serverPort = 3409 # access the server through port 3409, also the last 4 of my SID 

# AF_INET -> network using IPv4, SOCK_DRAM -> socket type, UDP socket
clientSocket = socket(AF_INET, SOCK_DGRAM) 

# Prepare Packet
message = input('Input lowercase sentence:') # gets the user to input a string and stores it in the var `message`

# Send 
#.enccode() converts `message` to a byte type
# (serverName, serverPort) is the destination address the packet is being sent to through the socket
clientSocket.sendto(message.encode(), (serverName, serverPort))

# Receive
# modifiedMessage -> the capitalized message from the server
# serverAddress -> the server's address, redundant since we already have it but technically could be passed in as the second variable in .sendto()
modifiedMessage, serverAddress = clientSocket.recvfrom(2028) # recvfrom() takes in a buffer size, 2048 bytes is certainly enough
print(modifiedMessage.decode()) # prints out the message after converting it back to a string from bytes

# Close
clientSocket.close() # closes the socket when the process terminates
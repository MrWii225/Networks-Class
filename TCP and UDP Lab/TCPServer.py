# Zachary Smith
# Lab 1 TCP Server, CSC4303

# Create
from socket import *

serverPort = 3409 # Listens on port 3409, last 4 of my SID

# AF_INET -> IPv4, SOCK_STREAM -> listening for TCP
serverSocket = socket(AF_INET, SOCK_STREAM) # creates a new socket

# Bind
serverSocket.bind(('', serverPort)) # binds the socket to listen on port 3409

# Listen
serverSocket.listen(1) # listen for connection requests, max 1 queued connections

print("The server is ready to receive")

# Accept
connectionSocket, addr = serverSocket.accept() # creates a new socket for the client, stores the return address

while True:
    # Receive
    sentence = connectionSocket.recv(1024).decode() # receives the packet from the client and decodes it 
    print(f"From Client: {sentence}")
    if (sentence == "quit"):
        sentence = "Goodbye!"
        connectionSocket.send(sentence.encode())
        break
    # Prepare Packet 
    capitalizedSentence = sentence.upper() # upper cases the string
    # Send
    connectionSocket.send(capitalizedSentence.encode()) # sends the capitalized sentence as bytes


# Close
connectionSocket.close() # closes the connection socket, not the server socket so the server socket can still listen

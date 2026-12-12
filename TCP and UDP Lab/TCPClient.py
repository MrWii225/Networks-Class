# Zachary Smith
# Lab 1 TCP Client, CSC4303

# Create
from socket import *

serverName = 'localhost'
serverPort = 3409 # last 4 of my SID

# AF_INET -> IPv4, SOCK_STREAM -> TCP
clientSocket = socket(AF_INET, SOCK_STREAM)

# Connect 
clientSocket.connect((serverName, serverPort)) # connects using the serverName and the port

while True:
    # Prepare Packet
    sentence = input("Input lowercase sentence: ")
    opCode = input("Input Code (0 - lower, 1 - upper, 2 - reverse): ")
    typeCode = 0
    lengthCode = len(sentence)
    header = typeCode.to_bytes(1, 'big') + int(opCode).to_bytes(1, 'big') + lengthCode.to_bytes(4, 'big')
    packet = header + sentence.encode()
    
    # Send 
    clientSocket.send(packet) # sends the sentence to the server as bytes

    # Receive 
    modifiedSentence = clientSocket.recv(1024) # receives the modified sentence from the server with a buffer of 1024 bytes

    print(f"From Server: {modifiedSentence.decode()}") 
    
    if (sentence == "quit"):
        break


# Close
clientSocket.close() # closes the socket 


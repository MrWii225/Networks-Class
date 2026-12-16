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
connectionSocket, addr = serverSocket.accept() # creates a new socket for the client, stores the return address, handshake

while True:
    # Receive
    packet = connectionSocket.recv(1024) # receives the packet from the client, since we'll only be sending smaller stuff, 1024 is enough to guarantee the whole thing makes it through 
    # Parsing the packet header
    typeCode = packet[0] # 1st byte
    opCode = packet[1] # 2nd byte
    length = int.from_bytes(packet[2:6]) # 3rd - 5th byte
    sentence = packet[6: len(packet)].decode() # the actual sentence
    
    if (sentence == "quit"):
        sentence = "Goodbye!"
        connectionSocket.send(sentence.encode())
        break

    # Prepare Packet 
    typeCode = 1 # responding

    try: # try-except will only send an error response when an exception is raised 
        print(f"From Client: {sentence}")
        if opCode == 0:
            response = sentence.lower() # lowercase
        elif opCode == 1:
            response = sentence.upper() # uppercase
        elif opCode == 2:
            response = sentence[::-1] # reverse
        else:
            raise ValueError(f"Unknown operation: {opCode}") # raises an error to send back to the client 
        responseCode = 20 # looks good

    except Exception as e:
        responseCode = 30 # error 
        response = str(e) # payload will be the error string

    lengthCode = len(response)
    header = typeCode.to_bytes(1, 'big') + responseCode.to_bytes(1, 'big') + lengthCode.to_bytes(4, 'big')
    packet = header + response.encode()
    
    # Send
    connectionSocket.send(packet) # sends the packet back to client


# Close
connectionSocket.close() # closes the connection socket

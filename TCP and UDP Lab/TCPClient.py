# Zachary Smith
# Lab 1 TCP Client, CSC4303

from socket import *

serverName = 'serverName'
serverPort = 3409

clientSocket = socket(AF_INET, SOCK_STREAM)

clientSocket .connect((serverName, serverPort))

sentence = input("Input lowercase sentence: ")

clientSocket.send(sentence.encode())

modifiedSentence = clientSocket.recv(1024)

print(f"From Server: {modifiedSentence.decode()}")

clientSocket.close()


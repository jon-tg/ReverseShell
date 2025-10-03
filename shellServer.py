from socket import *

serverPort = 8000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print("LISTENING & AWAITING INSTRUCTIONS")
connectionSocket, addr = serverSocket.accept()
print("CONNECTED TO: " + str(addr))
message = connectionSocket.recv(1024).decode()
print(message)
command = ""
while command != "exit":
	command = input("ENTER A COMMAND: ")
	connectionSocket.send(command.encode())
	message = connectionSocket.recv(1024).decode()
	print(message)

connectionSocket.shutdown(SHUT_RDWR)
connectionSocket.close()

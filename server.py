import socket
import time
import random
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('localhost', 9999))
s.listen(1)
(client_socket, client_address)= s.accept()
print("server connected")

while True:
    try:
        data = client_socket.recv(1024)
    except Exception as e:
        print(e)
        break
    else:
        if data.decode() != 'NAME' and data.decode() != 'EXIT' and data.decode() != 'RAND' and data.decode() != 'TIME':
            client_socket.send("you enter invalid data".encode())
        elif data.decode() == 'TIME':
            client_socket.send(time.ctime().encode())
            continue
        elif data.decode() == 'RAND':
            client_socket.send(str(random.randint(1, 11)).encode())
            continue

        elif data.decode() == 'NAME':
            client_socket.send("Tomer Server".encode())
            continue

        elif data.decode() == 'EXIT':
            client_socket.send("The server is closed".encode())
            client_socket.close()
            break

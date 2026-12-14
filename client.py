import socket

my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    my_socket.connect(('localhost', 9999))
    print("connected")
except Exception as e:
    print(e)
else:
    while True:
        x = input("Enter your msg: ")
        try:
            my_socket.send(x.encode())
        except Exception as e:
            print(e)
        else:
            print(my_socket.recv(1024).decode())
            if x == "EXIT":
                my_socket.close()
                break





















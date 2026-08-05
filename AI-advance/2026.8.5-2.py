"""
    
  客户端开发流程
    1.创建socket对象
    2.连接服务器，指定服务器的ip地址和端口号
    3.接受服务器端的连接
    4.给服务器端发送消息
    5.给客户端发送消息
    6.释放资源
    




"""
import socket
#   1.创建socket对象
sock_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#     2.连接服务器，指定服务器的ip地址和端口号
sock_client.connect(('127.0.0.1', 8888))

#     3.接受服务器端的连接
data = sock_client.recv(1024).decode('utf-8')

print(f"客户端收到{data}")

#     4.给服务器端发送消息
sock_client.send(b'hello server')

#     5.释放资源
sock_client.close()
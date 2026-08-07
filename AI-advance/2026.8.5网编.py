"""
TCP （打电话）

    1·通信步骤

        创建连接
        传输数据
        关闭数据

        
     2.特点
        面向连接的
      
        采用字节流理论无大小限制
        安全（可靠）协议
        效率相对较低
        区分客户端和服务器端




"""




# ------------------------------------------------------------------------

'''
网络编程也叫网络通信，socket通信，即：通信双方都有自己的socket对象，
数据在socket对象之间进行传输。 数据报包（UDP协议）或者字节流（TCP协议）的形式进行传输

大白话举例；
你和你朋友在交谈，其实是通过手机来实现的。

socket套接字
socket 模块
     socket（addressfamily,type ）
     （含义；用于创建socket对象。其中，参数addressfamily是地址族，type是协议类型）

'''
# import socket
# # 创建socket对象
# # 参一：AddressFamily ,地址族 即： ipv4还是ipv6，默认是ipv4 AF_INET（ipv4） AF_INET6（ipv6）
# # 参二：socket type socket类型 即：tcp还是UDP,默认值： SOCK_STREAM（TCP协议） SOCK_DGRAM（UDP协议）




# sock_obj = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# print(sock_obj)



"""

 网编案例,服务器和客户端交互

  服务器开发流程
    1.创建socket对象
    2.绑定ip地址和端口号
    3.设置最大监听
    4.等待连接
    5.给客户端发送消息
    6.接收客户端消息
    7.释放资源




细节
    客户端和服务器端是通过 字节流（bytes）的形式实现
"""
#   导包
import socket

#    1.创建socket对象 ipv4 字节流 tcp协议
sock_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


#     2.绑定ip地址和端口号
sock_server.bind(('127.0.0.1', 8888))

#     3.设置最大监听
sock_server.listen(5)
print("服务器已启动，等待客户端连接...")
#     4.等待连接
sock_accept_client, client_info = sock_server.accept()


#     5.给客户端发送消息
# b：将字符转为二进制字节流·（不能有中文）
sock_accept_client.send(b'hello ')
#     6.接收客户端消息
# recv：接收客户端发送的消息
msg = sock_accept_client.recv(1024).decode('utf-8')
print(f"服务器端收到{msg}")

#     7.释放资源
sock_accept_client.close()



# """
# 在文件2026.8.5-2.py中实现客户端开发流程
    
#   客户端开发流程
#     1.创建socket对象
#     2.连接服务器，指定服务器的ip地址和端口号
#     3.接受服务器端的连接
#     4.给服务器端发送消息
#     5.给客户端发送消息
#     6.释放资源
    




# """

# #   1.创建socket对象
# sock_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# #     2.连接服务器，指定服务器的ip地址和端口号
# sock_client.connect(('127.0.0.1', 10086))

# #     3.接受服务器端的连接
# data = sock_client.recv(1024).decode('utf-8')

# print(data)

# #     4.给服务器端发送消息
# sock_client.send(b'hello server')

# #     5.释放资源
# sock_client.close()





'''
案例：演示编解码

    细节:
    1.编码 = 把我们看懂的 转成 我们看不懂的
    '字符串'.encode(码表)
    2.解码 = 把我们看不懂的 转成 我们看懂的
    3.只要乱码了，原因只有一个，编解码不同
    4.英文字母，数字，特殊字符无论什么码表都只占一个字节，中文gbk码表占两个字节，utf-8码表占三个字节
    5.二进制数据特殊写法，即：b'特殊符号，字母，数字 ' 不能为中文





'''
# # 需求1：编码
# s1 = '黑马123abCD@#$%'
# print(s1.encode('utf-8'))
# print(s1.encode('gbk'))
# print(s1.encode())


# # 扩展：设置端口号重用，目的快速重启服务器（服务器关闭后，立即释放端口）
# sock_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)


# 参数一 当前的套接字对象，参数2：设置端口号复用选项参数三：设置端口号复用选项对应的值

"""
    模拟多任务版服务器端



"""
# #   导包
# import socket

# #    1.创建socket对象 ipv4 字节流 tcp协议
# sock_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


# #     2.绑定ip地址和端口号
# sock_server.bind(('127.0.0.1', 8888))

# #     3.设置最大监听
# sock_server.listen(5)
# print("服务器已启动，等待客户端连接...")

# while True:
#     try:

#         #     4.等待连接
#         sock_accept, client_info = sock_server.accept()
#         #     5.给客户端发送消息
#         # b：将字符转为二进制字节流·（不能有中文）
#         sock_accept.send(b'hello ')
#         #     6.接收客户端消息
#         # recv：接收客户端发送的消息
#         msg = sock_accept.recv(1024).decode('utf-8')
#         print(f"服务器端收到{msg}")

#     #     7.释放资源
#         sock_accept.close()
#     # sock_server.close()    服务器端一般关闭
#     except: 
#         pass
















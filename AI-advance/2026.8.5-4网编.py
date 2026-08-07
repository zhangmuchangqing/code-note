"""
    文件上传 客户端端

    案例:文件上传案例，客户端代码
    回顾：客户端实现流程
        1.创建客户端socket对象
        2.连接服务器ip 和 端口号
        3.关联数据源文件 读取内容,写给服务器端
        4.释放资源
"""
# 导包
import socket

# 1.创建客户端socket对象
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2.连接服务器ip 和 端口号
client_socket.connect(("127.0.0.1",6666))
# 3.关联数据源文件 读取内容,写给服务器端
# 3.1关联数据源文件
with open ('D:/1.txt','rb') as src_f:
    # 3.2循环读取数据
    while True:
        # 3.3读取数据
        bys = src_f.read(8192)
        # 3.4把读取到的数据写入到服务器端
        client_socket.send(bys)
        # 3.5判断是否读取到数据
        if len(bys)==0: 
            break
# 4.接受服务器端的提醒
# accept = client_socket.recv(8192)
# print(accept.decode("utf-8"))


# 5.释放资源
client_socket.close()

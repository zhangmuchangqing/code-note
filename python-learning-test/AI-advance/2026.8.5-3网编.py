"""
    文件上传 服务器端

    案例:文件上传案例，服务器端代码
    回顾：网编到服务器端实现流程
        1.创建服务器socket对象
        2.绑定ip 和 端口号
        3.设置最大监听
        4.等待客户端申请建立连接
        5.读取客户端上传的的文件数据，写到目的地文件
        6.释放资源
"""


# 导包
import socket
 #1.创建服务器socket对象
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#2.绑定ip 和 端口号
server_socket.bind(("127.0.0.1",6666))
# 3.设置最大监听
server_socket.listen(5)
#     4.等待客户端申请建立连接
accept_socket, client_info = server_socket.accept()

#     5.读取客户端上传的的(文件)数据
   
    # 5.1关联目的文件
with open ('D:/cs/python-learning-note/AI-advance/data/my.txt','wb') as des_f:
    # 5.2循环读取数据
    while True:
            
        # 5.3接受客户端上传的文件数据   8192字节 = 8kb
        bys = accept_socket.recv(8192) 
        # 5.4判断是否读取到数据
        if len(bys)==0: 
            break
        # 5.5把读取到的数据写入到目的文件中
        des_f.write(bys)
# 6.发送给客户端提醒
# accept_socket.send("文件上传成功".encode("utf-8"))

#7.释放资源(解释：关闭连接)
accept_socket.close()


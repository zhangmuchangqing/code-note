import socket   
socket_server = socket.socket()
# 绑定地址和端口（服务端）
socket_server.bind(('localhost', 8888))
# 数值为连接数量
socket_server.listen(1)
# 接受连接，conn为连接对象，addr为客户端地址
conn, addr = socket_server.accept()

# decode 将字节数组转换为字符串（接受客户端消息）
# encode 将字符串转换为字节数组（回复客户端消息）
data = conn.recv(1024).decode()

# 正则表达式
# 从头匹配字符串(第一个)
# match
#从头搜素匹配(第一个)
# search
# 全局匹配(所有)
# findall
# 正则表达式中带上"r"表示转义字符无效
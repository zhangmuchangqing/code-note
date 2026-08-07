"""
UDP协议
    1.面向无连接
    2.采用数据包方式传输数据，每个包不超过64kb
    3.不安全（不可靠）协议
    4.效率相对较高
    5.不区分客户端还是发送端，叫：发送端和接收端

编解码
    1.编码：encode()
    2.解码：decode()
    语法糖：b‘字母 数字 特殊符号’
端口号复用 
    socket.setsockopt()


"""
# ————————————————————————————————————————+=======================


'''



并行前提：多核运行，并发前提：单核运行




























'''





# ——————————————————————————————————————————————————————————————————————————————————————






'''
单任务，前边不执行完毕，后边绝对无法执行
'''
'''
案例:多任务（不带参）

多进程的目的
    它属于多任务的一种实现方式，目的是充分利用cpu资源，提高程序执行效率

实现方式
1.导包
2.创建进程对象
3.启动进程


'''


# 1.导包
import multiprocessing
import time



# 定义函数，表示编写代码
def coding():
    for i in range(10):
        # 休眠可以模拟耗时操作，更好的查看多任务的执行效果
        time.sleep(2)
        print(f'我是编写代码的进程，当前是第{i}遍')
# 定义函数，看电视
def watching():
    for i in range(10):
        time.sleep(0.2)
        print(f'我是看电视的进程，当前是第{i}遍')

# 通过main进程创建子进程
# 2.创建进程对象
if __name__ == '__main__':
    p1 = multiprocessing.Process(target=coding)
    p2 = multiprocessing.Process(target=watching)
# 3.启动进程

    p1.start()
    p2.start()



'''
案例：演示带参数的多进程


进程传参有两种方式
1.通过args参数传参，接受所有位置参数
2.通过kwargs参数传参,接受所有关键字参数



'''
# 需求：小明一边敲代码，一边看电视
# 定义函数，表示编写代码
def coding(name,count):
    for i in range(1,count+1):
        # 休眠可以模拟耗时操作，更好的查看多任务的执行效果
        time.sleep(0.2)
        print(f'我是{name}的编写代码的进程，当前是第{i}遍')
# 定义函数，看电视
def watching(name,count):
    for i in range(1,count+1):
        time.sleep(0.01)
        print(f'我是{name}的看电视的进程，当前是第{i}遍----------------------')


# 2.创建主进程（主线程）对象
if __name__ == '__main__':
    # 创建子进程对象
    p1 = multiprocessing.Process(target=coding,args=('小明',10))
    p2 = multiprocessing.Process(target=watching,kwargs={'name':'小红','count':10})
# 3.启动进程

    p1.start()
    p2.start()
























# ------------------------------------------------------------------------

'''
概述
    进一个进程（程序一个进程（程序），方便管理进程。
    程序释放的时候，该进程id也会释放。 即：进程id是可以重复使用的
目的
    1.查看子进程和父进程的关系，方便管理进程
    2.例如：杀死指定进程，创建子进程
格式：
    查看当前的进程id:
        os模块（operating，系统模块）的getpid()   get process id
        multiprocessing#current_process().pid属性   
    查看当前进程的ppid：     parent process id （父进程的id）
        os#ppid()   

细节：
    main中创建的进程，如果没有特定的指定，他的父进程都是main进程，
    而main进程的父进程是vscode进程
    


'''

import os
# 定义函数，表示编写代码
def coding(name,count):
    for i in range(1,count+1):
        # 休眠可以模拟耗时操作，更好的查看多任务的执行效果
        # time.sleep(0.2)
        print(f'我是{name}的编写代码的进程，当前是第{i}遍')
        print(f'当前子进程的id是：{os.getpid()}')
        print(f'当前父进程的ppid是：{os.getppid()}')
        
# 定义函数，看电视
def watching(name,count):
    for i in range(1,count+1):
        # time.sleep(0.01)
        print(f'我是{name}的看电视的进程，当前是第{i}遍----------------------')
        print(f'当前子进程的id是：{os.getpid()}')
        print(f'当前父进程的ppid是：{os.getppid()}')
        


# 2.创建主进程（主线程）对象
if __name__ == '__main__':
    # 创建子进程对象
    p1 = multiprocessing.Process(target=coding,args=('小明',10))
    p2 = multiprocessing.Process(target=watching,kwargs={'name':'小红','count':10})
# 3.启动子进程

    p1.start()
    p2.start()
# 查看主进程的信息
    print(f'main进程的pid是：{os.getpid()}，ppid是：{os.getppid()}')

    # ------------------------------------------------------------------------
"""
进程的注意点介绍
    1.进程之间不共享全局变量
    2.主进程会等待所有的子进程执行结束再结束

    


    
    
案例 ：演示进程的特点

进程的特点：
    1.进程之间数据是相互隔离的
    因为子进程相当于是父进程的“副本”，会将父进程的“main外资源”拷贝一份，即：各是各的
    2.默认情况下，主进程会等待所有的子进程执行结束再结束

"""
# 需求:定义1个公共的容器my_list，一个进程往my_list中写入数据，另一个进程从my_list中读取数据，
# 看是否能读取到，读到则打印，否则打印“读取失败”（ 进程之间数据是相互隔离的）

# 定义1个公共的容器my_list
my_list = []
# 定义函数，表示写入数据到my_list中
def writing():
    for i in range(10):
        my_list.append(i)
        print(f'添加数据：{i}')
        print(f'写入数据到my_list中，当前my_list的内容是：{my_list}')

# 定义函数，表示从my_list中读取数据
# 如果my_list为空，就打印“读取失败”
def reading():

 
     print(f'读取数据：{my_list}')

# 测试
if __name__ == '__main__':
    # 创建子进程对象
    p1 = multiprocessing.Process(target=writing)
    p2 = multiprocessing.Process(target=reading)
    # 3.启动子进程

    p1.start()
    p2.start()
# 相当于创建三个独立的my_list = []，只不过是名字不同但不会操作同一个全局变量


# 案例 ：演示进程的特点-主进程等待子进程执行结束
'''
进程的特点：
    1.进程之间数据是相互隔离的
    因为子进程相当于是父进程的“副本”，会将父进程的“main外资源”拷贝一份，即：各是各的
    2.默认情况下，主进程会等待所有的子进程执行结束再结束
        如果要设置主进程结束，子进程同步结束，方式如下
        思路1：设置子进程为守护进程
        思路2：强制关闭子进程

'''
# 定义函数，表示：子进程的目标函数
def work():
    for i in range(10):
        print(f'正在努力工作.....')
        time.sleep(0.2)
if __name__ == '__main__':
    # 创建子进程对象
    # 细节：进程的默认命名规则是：Process-编号，1，2,3,4，....
    p1 = multiprocessing.Process(target=work)
    # p1.daemon = True    # 思路1：设置p1为守护进程
    # 3.启动子进程
    p1.start()
# 主进程（main）休眠1秒，等待子进程执行结束
    time.sleep(1)
    # p1.terminate()    # 思路2：强制关闭子进程
    print('进程结束')



# ------------------------------------------------------------------------
"""
线程介绍

进程（分配）
线程（调度）:是CPU调度的基本单位,每个进程至少有一个线程，而这个线程就是我们通常说的主线程，
除了主线程外，还可以创建多个自定义线程。
线程是依附于进程执行,是CPU调度的基本单位




"""





# ------------------------------------------------------------------------
''''
案例：线程入门案例 一边吃边工作


线程的使用步骤：
    1.导包
    2.创建线程对象
    3.启动线程

    
线程和进程的关系：
1.进程是线程的容器，每个进程至少有一个线程。
2.线程是依附于进程执行，每个进程至少有一个线程（主线程栈）
3.进程之间数据是相互隔离的，（同一个进程中的）线程之间数据是共享的。


'''
# 1.导包
import threading

# 定义函数，表示线程的目标函数
def work():
    for i in range(1,10):
        print(f'正在努力工作.....')
    
def eat():
    for i in range(1,10):
        print(f'正在努力吃')
# 测试
if __name__ == '__main__':
    # 创建线程对象,分别关联连个目标函数
    t1 = threading.Thread(target=work)
    t2 = threading.Thread(target=eat)
    # 3.启动线程  只有启动后，所有线程才会对于cpu分配的资源进行调度
    t1.start()
    t2.start()




#  带参数的线程
# 定义函数，表示线程的目标函数
def work(name,num):
    print(f'线程名称：{name}')
    for i in range(1,num):
        print(f'{name}正在努力工作.....')
    
def eat(name,num):
    for i in range(1,num):
        print(f'{name}正在努力吃')
# 测试
if __name__ == '__main__':
    # 创建线程对象,分别关联连个目标函数
    t1 = threading.Thread(target=work,args=('张三',10))
    t2 = threading.Thread(target=eat,kwargs={'name':'李四','num':10})
    # 3.启动线程  只有启动后，所有线程才会对于cpu分配的资源进行调度
    t1.start()
    t2.start()

# ------------------------------------------------------------------------
# 扩展
# 切片的本质为浅拷贝



# ------------------------------------------------------------------------






'''
线程的注意点介绍
    1.线程之间执行是无序的
    2.主线程会等待所有的子线程执行结束再结束
    3.线程之间共享全局变量
    4.线程之间共享全军白哦能量数据出现错误问题




案例：演示多线程特点



多线程特点：
    1.线程执行具有随机性，原因是因为cpu在做着高效的切换
    2.默认情况下，主线程会等待所有的子线程执行结束再结束
    3.（同一进程的）线程间 数据共享
    4.多线程在操作共享数据时，可能会出现安全问题，可以使用互斥锁解决

    
CPU调度的策略
    1.均分时间片
    2.抢占式调度


'''
# 需求：创建多个线程，多次运行，观察结果
# 导包
import threading
# 定义对线程的目标函数
def print_info():
    time.sleep(0.2)
    current_thread = threading.current_thread()
    print(f'打印线程的名字：{current_thread.name}')

if __name__ == '__main__':
    # 创建10个线程观察其运行效果
    for i in range(10):
        t = threading.Thread(target=print_info)
        t.start()   
























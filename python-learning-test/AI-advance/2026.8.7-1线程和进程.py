# '''
# 案例：多线程的特点之守护线程

# 多线程特点：
#     1.线程执行具有随机性，原因是因为cpu在做着高效的切换
#     2.默认情况下，主线程会等待所有的子线程执行结束再结束
#     3.（同一进程的）线程间 数据共享
#     4.多线程在操作共享数据时，可能会出现安全问题，可以使用互斥锁解决



# '''
# # 导包
# import threading,time


# # 定义对线程的目标函数
# def work():
#     for i in range(10):
#         time.sleep(0.2)
#         print('工作中.......')
# # 测试
# if __name__ == '__main__':
#     # 创建一个线程
#     #守护线程写法1：daemon属性
#     # t = threading.Thread(target=work,daemon=True)
#      #守护线程写法2：setDaemon方法已过时，新版本暂时还支持，以后可能会移出掉
#     # t = threading.Thread(target=work)
#     # t.setDaemon(True)
# # 写法3：daemon属性
#     t = threading.Thread(target=work)
#     t.daemon = True
#     # 启动线程
#     t.start()
#     # 设置主线程休眠时间为1秒
#     time.sleep(1)
#     # 主线程等待子线程执行结束

#     print('主线程结束')




# #----------------------------------






# '''
# 案例：多线程的特点之数据共享

# 多线程特点：
#     1.线程执行具有随机性，原因是因为cpu在做着高效的切换
#     2.默认情况下，主线程会等待所有的子线程执行结束再结束
#     3.（同一进程的）线程间 数据共享
#     4.多线程在操作共享数据时，可能会出现安全问题，可以使用互斥锁解决



# '''

# # 需求：定义全局变量my_list=[],定义两个目标函数分别实现，添加，查看数据，
# # 最后创建两个线程，分别执行对应的任务，，观察结果
# # 导包
# import threading,time
# # 定义全局变量
# my_list = []
# # 定义目标函数，添加数据
# def add_data():
#     for i in range(10):
#         my_list.append(i)

# # 定义目标函数，查看数据
# def read_data():
#     print(my_list)

# # 测试
# if __name__ == '__main__':
#     # 创建线程
#     t1 = threading.Thread(target=add_data)
#     t2 = threading.Thread(target=read_data)
#     # 启动线程
#     t1.start()
#     t2.start()

'''
案例：多线程的特点之  多线程全局变量，可能出现的问题
 
多线程共享全局变量，出现问题的原因：
    累加次数不够
产生原因：
    线程1还没执行完（一个完整的动作）前，被线程2抢走了资源，就可能出问题
解决方法：
加锁思想，即：互斥锁：对共享数据进行锁定，保证同一时刻只有一个线程去操作,
(互斥锁会出现死锁和锁不住的问题)
互斥锁的步骤：
    定义互斥锁对象:mutex = threading.Lock()
    上锁：mutex.acquire()
    释放锁：mutex.release()

锁不住的情况：用的多把锁，
死锁的原因：未在合适的地方释放锁
死锁的结果：会造成应用程序的停止响应

'''
# 需求：定义两个函数，分别对全局变量累加100w次，创建两个线程，关联这两个函数，执行看效果
# 导包
import threading
# 定义全局变量
my_count = 0    
# 定义互斥锁
mutex = threading.Lock()



# 定义目标函数，累加100w次
def add_count():
    # 加锁
    mutex.acquire()
    global my_count
    for i in range(1000000):
        my_count += 1
    print(f"线程1值：{my_count}")
    # 释放锁
    mutex.release()
# 定义目标函数，累加100w次
def add_count2():
    # 加锁
    mutex.acquire()
    global my_count
    for i in range(1000000):
        my_count += 1
    print(f"线程2值：{my_count}")
    # 释放锁
    mutex.release()


# 测试
if __name__ == '__main__':
    # 创建线程1
    t1 = threading.Thread(target=add_count)
    # 创建线程2
    t2 = threading.Thread(target=add_count2)
    # 启动线程
    t1.start()
    t2.start()
  
# -----------------------------------------
'''
进程与线程（多任务）的区别
（线程依赖进程;
进程更消耗资源，不能共享全局变量，相对稳定；
线程更轻量级，可以共享全局变量，相对灵活）




关系对比    
    1.线程是依附在进程中的，没有进程就没有线程
    2.一个进程默认提供一条线程，进程可以创建多个线程
区别对比
    1.进程之间不共享全局变量
    2.线程之间共享全局变量，但要注意资源竞争的问题，解决问题：互斥锁
    4.进程是操作系统资源分配的基本单位，线程是cpu调度的基本单位
    5线程不能够独立执行，必须存在进程中
    6.python中多进程开发比单进程多线程开发稳定性要强

优缺点对比
    1.进程：
        优点：可以多核
        缺点：资源开销大
    2.线程：
        优点：资源开销小
        缺点：不能多核，只能利用单核

'''
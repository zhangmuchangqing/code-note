
'''
案例：演示递归入门

递归介绍
    概述：
        方法自己调用自己的情况就叫递归
    
    经典案例：
        1.阶乘
        2.斐波那契数列
        3.文件夹拷贝
        4.服务器文件整理
    核心要点
        1，递归必须要有出口，否则容易造成死递归
        2，递归调用次数不能过多，否则容易造成死递归
        3，递归必须有规律
    要搞定递归，掌握两点
        1.分析递归
        2，找规律


顺序表的存储方式
    解释：顺序表有数据区和信息区两部分组成

    特点： 数据区和信息区在一起的  一体式存储  扩容只能整体搬迁
          数据区和信息区分开存储的  分离式存储 可以直接让信息区指向新的  数据区即可 不用整体搬迁
    顺序表扩容策略
        思路1：每次增加固定的容量   拿时间换空间
        思路2：每次扩容，容量翻倍   拿空间换时间


        顺序表增加元素的三种方式
        a 表尾端插入元素   o（1）
        b 非保序的元素插入 o（1）
        c 保序的元素插入   o（n）
链表  属于线性结构在存储时不要求连续的内存空间，只要有地就行，可以理解为它是用来解决顺序表的弊端的（必须要有足够的连续空间，否则扩容失败）
  （适合增删）
    组成  是由节点组成的一条式子。例如：车
        节点  是由数据域（元素域）和地址域（链接域）两部分组成
            分类
                单向链表    节点由一个数值域一个地址域组成，前边节点的地址域存储的是后续节点的地址  最后1个节点的地址域为none
                单向循环链表 
                双向链表
                双向循环链表



'''
# 案例：阶乘
'''
过程   

factorial(1)                  1
    return 1

 factorial(2)
    return 3 * factorial(1)   2*1=1

factorial(3)
    return 3 * factorial(2)   3*2=6

factorial(4)
    return 4 * factorial(3)   4*6=24

factorial(5)
    return 5 * factorial(4)   5*24=120

main函数
    print(factorial(5))





'''



# def factorial(n):
#     # 出口
#     if n == 1:
#         return 1
#     # 规律
#     return n * factorial(n-1)

# print(factorial(5))


# 自定义代码 模拟链表




'''
思路分析
    1，自定义singlenode类 表示 节点类
       属性
            item   数值域（元素域）
            next   地址域（链接域）
    
            
    2  自定义singlylinkedlist类 表示 链表
        属性
            head   链表头节点
        行为
            is_empty   判断链表是否为空
            length   获取链表长度


'''

# 自定义singlenode类 表示 节点类
from anyio import current_effective_deadline


class singlenode:
    def __init__(self,item):
        self.item = item     # 数值域（元素域）
        self.next = None     # 地址域（链接域）
# 自定义singlylinkedlist类 表示 链表
class singlylinkedlist:
    def __init__(self,node=None):
        self.head = node     # 链表头节点
    def is_empty(self):
    #   思路：判断头结点是否为NONE,如果为none，则链表为空
    # # 写法一
    #     if self.head == None:
    #         return True
    #     else:
    #         return False
    # 写法二  三元表达式
        # return True if self.head is None else False
    # 写法三
        return self.head is None
       
    
    def length(self):
        #3.1创建游标，游标指向头结点
        cur = self.head
        #3.2创建计数器，记录节点个数
        count = 0
        #3.3遍历链表，直到游标指向none
        while cur is not None:
            count += 1
            cur = cur.next
        return count
    # 遍历链表
    def travel(self):
        cur = self.head
        while cur is not None:
            print(f"数值域{cur.item}")
            cur = cur.next


# 在头结点插入元素
    def add1(self,item):
        # 设置新节点
        new_node = singlenode(item)
        # 新节点地址域指向头结点
        new_node.next = self.head
        # 头结点指向新节点
        self.head = new_node
#在尾结点插入元素
    def add2(self,item):
        # 封装新节点
        new_node = singlenode(item)
        # 判断列表是否为空
        if self.is_empty():
            self.head = new_node
        else:
            # 遍历链表，直到尾结点
            cur = self.head
            while cur.next is not None:
                cur = cur.next
            # 尾结点指向新节点
            cur.next = new_node
# 在指定位置插入元素
    def add3(self,item,pos):
        # 判断位置是否有效
        if pos <= 0:
            # 插入头头结点
            self.add1(item)
            
        elif pos >= self.length():
            # 插入尾结点
            self.add2(item)
        else:
            # 插入指定位置，需找到插入位置前的节点
            cur = self.head
        #    定义变量
            count = 0
            # 遍历链表，直到找到插入位置前的节点
            while count < pos - 1:
                cur = cur.next
                count += 1
            # 封装新节点
            new_node = singlenode(item)
            # 设置新节点的地址域指向插入位置前的节点的后续节点    设置新节点后面的
            new_node.next = cur.next    
            # 插入位置前的节点指向新节点       设置新节点前面的
            cur.next = new_node
# 删除指定元素
    def remove(self,item):
    # 创建游标（表示头结点），默认从头节点开始
        cur = self.head
        # 定义变量，记录要删除节点的  前驱节点
        pre = None
        # 遍历链表，直到找到要删除的节点
        while cur is not None:
            if cur.item == item:
                if cur == self.head:
                  # 删除头结点
                  self.head = cur.next
                else:
                    pre.next = cur.next
                    cur = None  #删除节点断开连接
                return 
            else:
                # 走到这里说明当前的节点不是要删除的节点，就：游标后移，变量代替当前节点
                pre = cur
                cur = cur.next
# 查找节点
    def search(self,item):
        # 创建游标（表示当前节点）
        cur = self.head
        # 遍历链表，直到找到要查找的节点
        while cur is not None:
            if cur.item == item:
                return True
            cur = cur.next
        return False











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
class singlenode:
    def __init__(self,item):
        self.item = item     # 数值域（元素域）
        self.next = None     # 地址域（链接域）
# 自定义singlylinkedlist类 表示 链表
class singlylinkedlist:
    def __init__(self,node=None):
        self.head = node     # 链表头节点
    def is_empty(self):
        pass
    
    def length(self):
        pass    
    def travel(self):
        pass
    def delete(self,item):
        pass
    def search(self,item):
        pass
    def display(self):












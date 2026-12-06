'''
排序算法的分为稳定和不稳定
   区别：
      稳定：在排序过程中，相同的元素的相对顺序保持不变   冒泡 插入 归并 计数排序
      不稳定：在排序过程中，相同元素的相对顺序可能会改变  选择 快速 希尔  堆排序




# 冒泡排序
概念：（默认升序排序）
   1. 冒泡排序是一种简单的排序算法，它通过重复地交换相邻的元素来将它们按顺序排列。
   2. 相邻元素两两比较，大的往后走，这样第一轮比较完毕后，最大值就在最大索引处，每一轮都会找到一个最大的
   3. 这个过程会重复进行，直到所有元素都被排序。

要素         i为外循环  j为内循环
    i 1，比较的总轮数      列表长度-1
    j 2.每轮比较的总次数    列表长度-1-轮数（索引，从0开始）
      3谁和谁比           索引j和j+1位置的元素比较  

      
      形参  函数定义
      实参  函数调用

      

python中的交换是   a,b= b,a





面试  扩展


   外循环的  -1是什么意思 
  减少比较的轮数，提高效率
   内循环的  -1是什么意思
  为了防止索引越界，所以要减1
   内循环的  -i是什么意思？
   减少比较的轮数，提高效率

   
   
'''

# 时间复杂度O(n^2)
# # 定义函数
# def  buuule_sort(list):
#     n=len(list)
#     for i in range(n-1):
#         for j in range(n-i-1):
#             if list[j]>list[j+1]:
#                 list[j],list[j+1]=list[j+1],list[j]


# 优化版
#  时间复杂度O(n)  最好情况

# 函数实现
# def bubble_sort(list):
#     n=len(list)
#     # 交换的总轮数
#     for i in range(n-1):    #   i 从0开始
#         ccount=0
#         # 每一轮的交换
#         for j in range(n-i-1):
#             if list[j]>list[j+1]:
#                 #计算交换次数 
#                 ccount+=1
#                 list[j],list[j+1] = list[j+1],list[j]
#                 # 打印交换的元素
#         print(f'第{i+1}轮比较，比较次数为{ccount}')

#         if ccount==0:
#             break


    

    



# # 测试
# if __name__ == '__main__':
#     list = [3,2,1,4,5]
#     bubble_sort(list)
   



# 选择排序   待排序的数据元素中选出最小（或者最大）的一个元素，存放在序列的起始位置

from yaml import Node


def change (list):
    # 列表长度
    n=len(list)
    # 外循环控制比较轮数
    for i in range(n-1):
        # 最小值的下标
        min_index=i
        # 内循环控制比较次数
        for j in range(i+1,n):
            # 比较当前元素获得最小值
            if list[j]<list[min_index]:
                min_index=j
        if min_index!=i:
            list[i],list[min_index]=list[min_index],list[i]


# 插入排序   将数据插入到已经排好序的有序数据中  适用用于少量的排序
#   基本思想   有2个序列，有序序列和无序序列，将无序序列中的每一个元素插入到有序序列中
def  insert_sort(list):
    n=len(list)
    # 轮数
    for i in range(1,n):#  i  1 2 3 4    (序列分别对应:0,1,2,3)
    # 每轮比较的次数
       for j in range(i,0,-1):#  j  1    2,1    3,2,1      4,3,2,1
            # 比较无序序列中的元素j和有序序列中的元素j-1
            if list[j-1]>list[j]:
                list[j-1],list[j]=list[j],list[j-1]
            else:
                break











# 二分查找---递归版本   条件:有序列表  时间复杂度O(logn)
def binary_search(list,item):
    '''
    :param list: 有序列表
    :param item: 要查找的元素
    :return: True: 如果元素在列表中，返回True；否则返回False
    
    '''
    # 列表长度
    n=len(list)
    # 递归的出口条件
    if n==0:
        return False    
    # 中间值下标  对n进行向下整数
    mid=n//2
    if item == list[mid]:
        return True
    # 小的话，去左边查找
    elif item < list[mid]:
        # 返回左边查找的结果,列表为[:mid]，不包含mid
        return binary_search(list[:mid],item)
    else:
        # 返回右边查找的结果,列表为[mid+1:]，包含mid
        return binary_search(list[mid+1:],item) 

    


    # 二分查找-非递归
    def binary_search_non_recursive(list,item):
        '''
        :param list: 有序列表
        :param item: 要查找的元素
        :return: True: 如果元素在列表中，返回True；否则返回False
        
        '''

    # 定义列表的开始和结束索引
    start=0
    end=len(list)-1
    # 循环查找
    while start<=end:
        # 中间值下标  对n进行向下整数
        mid=(start+end)//2
        if item == list[mid]:
            return True
        # 小的话，去中指前查找，即修改end的值
        elif item < list[mid]:
            # 更新结束索引
            end=mid-1
        else:
            # 大的话，去中指后查找，即修改start的值
            # 更新开始索引
            start=mid+1
    # 如果没有找到元素，返回False
    return False










# 树  非线性结构


# 术语
    # 节点的度 一个节点含义含有的子节点的个数称为该节点的度
    # 树的度：最大的  节点的 度
    # 叶节点或者终端节点：度为零的节点
# 特点：
    # 每个节点有零个或多个子节点
    # 没有父节点的节点称为根节点
    # 每一个非根节点有且只有一个父节点
    # 除了根节点，每个子节点可以分为多个不想交的子树
    # 没有子节点的节点称为叶子节点



# 树的种类
# 无序树 树中任意节点的子节点之间没有特定的顺序关系
# 有序树 树中任意节点的子节点之间有特定的顺序关系
# 霍夫曼树又称最优二叉树  （用于信息编码） 带权路径最短的二叉树
 # B树 一种对读写操作进行优化的自平衡的二叉查找树，能够保持数据有序，拥有多余两个的子树


    # 二叉树 每个节点最多有两个子节点的树
           
        #分类
            # 完全二叉树 除了最后一层，其他层的节点都满，且最后一层的节点都从左到右连续排列，只在最后是缺少的
            # 满二叉树 每个节点都有两个子节点，且最后一层的节点都从左到右连续排列，都是满的 （层次存储的时候，从左到右控制节点产生）
            # 非完全二叉树 除了最后一层，其他层的节点都满，且最后一层的节点都从左到右连续排列，在中间是缺少的
            # 平衡二叉树  每个节点的左子树和右子树的高度差不超过1  (防止树变成链表)
            # 排序二叉树  （对数据排序  检索起来速度快)  
               # 顺序    广度优先 ：一层一层      深度优先：前序（根左右）  中序（左根右）  后序（左右根）                     
    二叉树的存储
        # 顺序存储    将二叉树存储在固定的数组中   （直接存数据，节省空间）
        # 链式存储     对于节点的个数无法确定，常见树的存储表示都转换成二叉树进行处理，子节点个数最多为2 （容易找到子节点，父节点关系）
        # （元素域，地址域lchild（左子树），地址域rchild（右子树））
    
# 二叉树的性质
# 1.在二叉树的第i层上至多有2^i-1个节点    例 第三层 有4个节点
# 深度为k的二叉树至多有2^k-1个节点    例 深度为3的二叉树至多有2^3-1=7个节点
# 对于任意一颗二叉树，如果其叶结点说为n，而度数为2的结点总数为m，则n=m+1
# 最多有n个结点的完全二叉树的深度为log2（n+1）
# 对于完全二叉树，若你从上至下，从左至右编号，则编号为i的结点，其左孩子编号必为2i，其右孩子编号必为2i+1，其父节点的编号必为 i//2(i=1时为根，除外)




# 二叉树的广度优先
# 完全二叉树

# 代码实现
    # 定义Node类，表示二叉树的节点
class Node:
        def __init__(self,item,lchild=None,rchild=None):
            self.item=item    #  元素域，即：节点存储的数据 
            self.lchild=None  # 左子树
            self.rchild=None  # 右子树
    # 定义BinaryTree类，表示二叉树
class BinaryTree:
        # 初始化
        def __init__(self,root=None):
            self.root=root #根节点，类似于：链表的self.head头结点
        # 定义add函数,表示:添加节点
        def add(self,item):
            '''
            :param item: 要添加的元素
            :return: None
            '''
            # 创建节点
            node=Node(item)
            # 如果根节点为空，直接赋值给根节点
            if self.root is None:
                self.root=node
                return
            # 创建队列,添加根节点到队列中
            quene=[]
            quene.append(self.root)
            # 通过while Ture 死循环 ，找到空缺的节点位置
            while True:
            # 获取队列中的第一个元素
                new_node =quene.pop(0)
                # 判断当前节点的左子树是否为空
                if new_node.lchild is None:
                    new_node.lchild=node
                    return
                else:
                    quene.append(new_node.lchild)
                # 判断当前节点的右子树是否为空
                if node.rchild is None:
                    new_node.rchild=node
                    return
                else:
                    quene.append(new_node.rchild)



        # 定义breadth（）函数，表示广度优先遍历（逐层有优先，一层一层的遍历）
        def breadth(self):
            '''
            :return: None
            '''
            if self.root is None:
                return
            # 创建队列,添加根节点到队列中
            quene=[]
            quene.append(self.root)
            # 通过while Ture 死循环 ，遍历队列中的元素
            while len(quene)>0:
                # 取出数据
                node = quene.pop(0)
                print(node.item,end=" ")
                # 判断左右子节点是否为空
                if node.lchild is not None:
                    quene.append(node.lchild)
                if node.rchild is not None:
                    quene.append(node.rchild)
               
        

        # 定义preorder（）函数，表示前序遍历（根左右）
        def preorder(self,root):
            '''
            :return: None
            '''
            if root is None:
                print(root.item,end=" ")
                
            # 递归调用前序遍历函数(根)
            self.preorder(root)
            # 递归调用前序遍历函数(左)
            self.preorder(root.lchild)
            # 递归调用前序遍历函数(右)
            self.preorder(root.rchild)
            
        # 定义inorder（）函数，表示中序遍历（左根右）
        def inorder(self,root):
            '''
            :return: None
            '''
            if root is None:
                print(root.item,end=" ")
               
                # 递归调用中序遍历函数(左)
                self.inorder(root.lchild)
                # 递归调用中序遍历函数(根)
                self.inorder(root)
                # 递归调用中序遍历函数(右)
                self.inorder(root.rchild)
        
            
        # 定义postorder（）函数，表示后序遍历（左右根）
        def postorder(self,root):
            '''
            :return: None
            '''
            if root is None:  
                # 递归调用后序遍历函数(左)
                self.postorder(root.lchild)
                # 递归调用后序遍历函数(右)
                self.postorder(root.rchild) 
                # 递归调用后序遍历函数(根)
                print(root.item,end=" ")
            
        # 定义测试函数
        def test(self):
            # 测试节点
            node=Node(1)
            print(node.item)
            print(node.lchild)
            print(node.rchild)  
            # 测试二叉树
            BT=BinaryTree(node)
            print(BT.root)
            print(BT.root.item)
# 模拟队列取元素
        def qu(self):
       # 创建队列
            quene=[]
            quene.append("A")
            quene.append("B")
            quene.append("C")
        # 模拟从队列中去除元素
            print(quene.pop(0))    #   pop 删除索引为0的元素,并返回该元素,即:模拟从队列中获取元素    

# 广度优先测试
def breadth_test(self):
  bt = BinaryTree()
  bt.add(0)
  bt.add(1)
  bt.add(2)
  bt.add(3)
  bt.add(4)
  bt.add(5)
  bt.add(6)
  bt.add(7)
  bt.add(8)
  bt.breadth()



# 前中后序遍历测试
def preorder_test(self):
    bt = BinaryTree()
    bt.add(0)
    bt.add(1)
    bt.add(2)
    bt.add(3)
    bt.add(4)
    bt.add(5)
    bt.add(6)
    bt.add(7)
    bt.add(8)
    print("前序遍历结果为：",end=" ")
    bt.preorder(bt.root)
   
    print("中序遍历结果为：",end=" ")
    bt.inorder(bt.root)

    print("后序遍历结果为：",end=" ")
    bt.postorder(bt.root)
   




    
        

            



# 编写测试函数，用于测试对应得到功能
if __name__ == '__main__':
    bt=BinaryTree()
    bt.test()





# 创建队列
quene=[]
quene.append("A")
quene.append("B")
quene.append("C")
# 模拟从队列中去除元素
print(quene.pop(0))    #   pop 删除索引为0的元素,并返回该元素,即:模拟从队列中获取元素    



# 快速排序
# 通过一趟排序将要排序的数据分割成两部分，其中一部分的所有数据都比另外一部分的所有数据都要小，
# 然后再按此方法对这两部分数据分别进行快速排序，整个排序过程可以递归进行，以此达到整个数据变成有序序列
# 递归思想
# 代码实现



# 最优时间复杂度：O(nlogn)
# 最坏时间复杂度：O(n^2)
# 算法稳定性  不稳定
def quick_sort(my_list,start,end):
    '''
    :param my_list: 待排序列表
    :param start: 开始索引  索引值从0开始
    :param end: 结束索引   索引值列表长度-1
    :return: 
    
    '''
# 核心细节：如果start大于等于end，说明只有一个元素，无需排序
    if start>=end:
        return

# 定义变量left和right,分别表示:分界值左,右的索引
    left=start
    right=end
    # 定义变量mid，表示：分界值，假设列表索引为start的值为 分界值
    mid=my_list[start]
    # 具体的查找过程  部分界值小的数据，放分界值左边
    # 循环操作，只要分界值右边的数据比分界值大，right-1，直至循环结束
    while right>left and my_list[right]>=mid:
        right-=1
    # 走到这里，说明my_list[right]比分界值小，放左侧
    my_list[left]=my_list[right]

    # 把分界值左边  比分界值大的数据模，放分界值右边
    # 循环操作，只要分界值左边的数据比分界值小，left+1，直至循环结束
    while left<right and my_list[left]<=mid:
        left+=1
    # 走到这里，说明my_list[left]比分界值大，放右侧
        my_list[right]=my_list[left]
    # 走到这里，循环结束  即：分界值的位置已经找到，赋值即可
    my_list[left]=mid
    # 递归调用快速排序函数(左)
    quick_sort(my_list,start,left-1)
    # 递归调用快速排序函数(右)
    quick_sort(my_list,left+1,end)

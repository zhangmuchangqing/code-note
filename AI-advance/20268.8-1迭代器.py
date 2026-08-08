"""
案例：演示自定义迭代器
迭代器（根据规则所有数据已经生成，但是没有立即使用）介绍
    概述;
    自定义的类，只要重写__iter__方法和__next__方法，就可以成为迭代器
    目的；
    隐藏底层的逻辑，让用户使用更方便
    惰性加载，用的时候才会获取
优势：惰性计算和高效的内存使用
    适合处理大型数据集或流数据
回顾：for循环的实现
     for i in 可迭代类型
        pass


"""
# 需求：模拟range()函数,实现自定义迭代器
# range()函数的实现
for i in range(1,10):
    print(i)
print("-----------------")
# 自定义迭代器的实现
class MyIterator:
    # 重写__iter__魔法方法，初始化属性，指定：范围
    def __init__(self,start,end):
        # 当前值，默认开始时的值
        self.current_value = start
        # 结束值
        self.end = end

    # 重写interator魔法方法，返回当前值，并更新当前值
    def __iter__(self):
        return self
    # 重写__next__魔法方法，返回当前值，并更新当前值
    def __next__(self):
       
        if self.current_value >= self.end:
            # 抛出异常，迭代结束
            raise StopIteration
        #走到这说明当前值合法，返回当前值，并更新当前值
        # value = self.current_value
        # self.current_value += 1
        # return value

        # 效果同上，代码更简单
        self.current_value += 1
        return self.current_value - 1


# for循环
for i in MyIterator(1,10):
    print(i)
# next()函数
it = MyIterator(1,3)
print(next(it))
print(next(it))








'''

案例：演示生成器-推导式写法
生成器
    所谓的生成器，就是根据规则，用一部分生成一部分数据，而不是一次生成所有数据
    优势：节约内存，
实现方式
    1.推导式写法
    2. yiled关键字
'''
# 场景1：推导式写法
# 需求1：生成1-10的整数
gen = (i for i in range(1,10))
print(gen)
# 生成器的类型是generator
print(type(gen))



# 需求2：生成1-10的偶数
# 1.推导式写法
gen = (i for i in range(1,10) if i % 2 == 0)
print(gen)


# 需求3 如何从生成器中获取数据
# 思路1: 用next()函数获取数据
print(next(gen))

# 2. 用for循环获取数据
for i in gen:
    print(i)

# 验证 生成器的目的  就是可以减少内容占用
import sys
my_list = [i for i in range(1,10)]
my_gen = (i for i in range(1,10))
# 内存占用
print(f"列表占用内存：{sys.getsizeof(my_list)}")
print(f"生成器占用内存：{sys.getsizeof(my_gen)}")


# 场景2：yiled关键字
# 1.定义函数,存储到生成器中,并返回
def my_generator():
    # 原写法
    # 创建
    # my_list = []
    # for i in range(1,10):
    # 添加
    #     my_list.append(i)
    # 返回
    # return my_list


# 效果类似上面的代码,
# yield关键字做了三件事,1创建生成器对象2,把值存储到生成器中3,返回生成器
    for i in range(1,10):
        yield i
# 测试
my_gen = my_generator()
print(next(my_gen))
print(next(my_gen))
print(next(my_gen))

for i in my_gen:
    print(i)
print("-----------------")

'''


'''

   




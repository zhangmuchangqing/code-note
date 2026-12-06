"""
生成器的应用---数据迭代器dataloader的封装

# 案例：批量生成个词


"""
from ast import Expression
import math

def dataseet_loader(bath_size):
    ''''
    :param bath_size: 每批次的歌词条数
    :return: 生成器，每个元素都是一个批次的数据，例如（1条歌词,2条歌词，3条歌词 ）
    
    '''

    # 读歌词
    with open('歌词的文件目录', 'r') as f: 
        # 读取所有行
        lines = f.readlines()
    
    # 计算共有多少个批次     math.ceil()向上取整   math.floor()向下取整
    batch_num = math.ceil(len(lines) / bath_size)
    # for循环方式，获取到每批次的数据，放到生成器中，并返回
    for idx in range(batch_num):
        # 第1批歌词，批次索引（idx=0），歌词为第1条~第八条，索引为：0~7
        # 第2批歌词，批次索引（idx=1），歌词为第9条~第16条，索引为：8~15
        # 第3批歌词，批次索引（idx=2），歌词为第17条~第24条，索引为：16~23
        # # 计算当前batch的起始索引
        # start_idx = i * bath_size
        # # 计算当前batch的结束索引
        # end_idx = min(start_idx + bath_size, lyrice_num)
        # # 提取当前batch的歌词
        # batch_lines = lines[start_idx:end_idx]
        # # 返回当前batch的歌词
        yield lines[idx * bath_size:(idx + 1) * bath_size]

# 测试
dl = dataseet_loader(8)
print(next(dl))
print(next(dl))
print(next(dl))


for batch_lines in dl:
    print(batch_lines)


'''
案例：演示property属性的用法
property属性介绍
    概述/目的/作用
        把 函数  当作 变量来使用
    实现方式：
        方式一：装饰器
        方式二：类属性

property的装饰器用法：
    @property                修饰  获取值的函数
    @获取值的函数名.setter     修饰   设置值的函数


    之后，就可以直接.上述的函数名 来当做变量直接用
property类属性的用法：
    类属性名 = property(获取值的函数, 设置值的函数)

    之后，就可以直接 上述的函数名 来当做变量直接用
        
        
        
'''
# 装饰器
# 需求：定义学生类，私有属性 age ，通过property实现简化调用
# 定义学生类
# class Student:
#     # 1.1私有属性
#       def __init__(self):
#         self.__age = 10
#     # 1.2提供公共的方式
# @property
# def age(self):

#         return self.__age
# @age.setter
# def age(self, value):
# # 可以在这里对传入的age值做判断，但是一般不做，重要字段才会做判断
# # 因为实际开发中数据是从前端传过来的，已经做过判断了，这里做属于二次校验
#         self.__age = value
# # 测试
# if __name__ == '__main__':
#     #  2.1创建学生对象
#     stu = Student()
#     #  2.2设置值
#     stu.age = 20
#     #  2.3获取值
#     print(stu.age)


# 需求：定义学生类，私有属性 age ，通过property充当类属性用
# 定义学生类
class Student:
    # 1.1私有属性
    def __init__(self):
        self.__age = 10
    # 1.2提供公共的方式
    def get_age(self):
        return self.__age
    def set_age(self, age):
         self.__age = age
# 1.3封装上述函数为类属性
# 参1：获取值的函数  参2：设置值的函数
    age = property(get_age, set_age)

# 测试
if __name__ == '__main__':
    #  2.1创建学生对象
    stu = Student()
    #  2.2设置值
    stu.age = 20
    #  2.3获取值
    print(stu.age)


'''
案例：演示正则表达式的用法 校验单个字符



正则表达式介绍：
    概述
        正确的，符合特定规则的 字符串 
        regular Expression 正则表达式，简称：re
    细节
    1.学正则表达式，就是学正则表达式的规则，不用背 直接上网搜
    2，关于正则学习的要求：能用我们所讲的规则 看懂别人写的正则表达式，且会简单的修改
    3.正则不独属于python，像java、c++，go等语言都有正则表达式库
    步骤
    1.导入re模块
    2，正则匹配
    3.获取匹配结果


    正则常用的规则
        1. \d 匹配任意数字
        2. \D 匹配任意非数字
        3. \w 匹配任意字母或数字或下划线
        4. \W 匹配任意非字母或数字或下划线
        5. \s 匹配任意空格
        6. \S 匹配任意非空格
        7. \b 匹配单词边界
        8. \B 匹配非单词边界
        9. \A 匹配字符串开头
        10. \Z 匹配字符串结尾
        11. \z 匹配字符串结尾，不包含换行符
        12. \n 匹配换行符 
        13. \r 匹配回车符
        14. \t 匹配制表符
        15. \v 匹配垂直制表符
        16. \f 匹配换页符
        17. \0 匹配空字符
        18. \ 匹配任意字符，除了换行符
      


 
 
 
 
 
 
 
 
 '''
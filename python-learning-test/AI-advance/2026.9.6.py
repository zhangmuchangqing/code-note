
from tenacity import P


class Person:
    v=100

    def __init__(self,a,b):
        self.a=a
        self.b=b
def run (self):
        print("run run run")
def eat():
        print("eat eat eat")
person=Person(1,2)

# 类属性的动态添加
# c= input("请输入一个类属性：")
# c_value= input("请输入该类属性的值：")

# person.__setattr(person,c,c_value) 
# result=person.__getattribute__(c)
# print(result)

# 类方法的动态添加  同样的方式
# 先创建一个类方法def eat()

person.__setattr__("eat1",eat)

e = person.__getattribute__("eat1")
e()


print(dir(Person)  )



# 类的反射机制
# 反射指的是一个对象具有检测、访问、修改自身属性的能力
# 反射本质上就是在使用四个内置函数，然后对属性进行增删改查

#代码 案例
class web:
    def index(self):
          print("我是首页")
    def user(self):
          print("我是用户页")
    def page404(self):
        print("404页面")
web1=web()
# 检测web类中是否含有coures属性
# 如果有，返回True
# 如果没有，返回False
# r= hasattr(web1,"coures")
# print(r)
# # 设置web类中coures属性
# if hasattr(web1,"coures"):
#     print("coures属性已存在")
# else:
#     def coures():
#         print("我是课程页")
#     setattr(web1,"coures",coures)
# # 获取
# course1 = getattr(web1,"coures")
# course1()

# # 删除web类中coures属性
# delattr(web1,"coures")
# # 检测web类中是否含有coures属性
# r= hasattr(web1,"coures")
# print(r)



# 代码案例  -用户输入转到想要去的页面
def to_page():
    # 用户输入转到想要去的页面
    page= input("请输入要转的页面：")
    if hasattr(web1,page):
        getattr(web1,page)()
    else:
        print("用户页面输入错误，进入404页面")
        web1.page404()

to_page()


'''
# 梳理python工程开发的层次结构
# 工程层级的划分
工程
包
模块（.py文件）
类                函数              变量
(属性和方法)       (函数和变量)


# 关于包中 __init__.py文件的执行

一个文件中只要包含了__init__.py文件，那么这个文件就被认为是一个包
当导入某一个包时，会自动执行该包中的__init__.py文件，
在同一个文件中导入该包中多个模块时 __init__.py 文件只会自动执行一次
无论导入多少次，__init__.py 文件只会自动执行一次



# 导入包的两种方式
1.import 导入时只能导入到模块   as  别名                      直接使用别名.函数名()/类名()          一个包中函数过多时（模糊导入）
2.from 导入时模块名 import  导入的模块中的类名()/函数名()        直接使用类名()/函数名()              一个包中类过多时（精准导入）
（使用from导入的时候from后边跟的是一个到模块的路径后边 
再跟上import关键字在import后面具体导入的类的名称或者函数的名称
导入多个函数或者类的话用逗号隔开）

#注意
如果不是同级的包，需要在导入前添加包的路径
import sys
sys.path.append("路径")



# _init_.py文件在导包中的作用


结论：
1、如果我们使用import导入的时候，如果只写到包的层级，那么包下边的模块不可以被使用
2、在init文件中批量导入一些包，然后通过包名的方式直接调用

__all__是用来控制我们使用*导入的时候，暴露出去的可导出的函数，变量，模块等

# 揭密__name__
1、当我们直接运行__name__这个变量所在的文件（模块）的时候，这个__name__的值就是__main__
2.当我们不是直接运行__name__这个变量所在的文件（被导入运行）的时候，这个__name__的值就是所在路径的名称

“1”这种情况：
我们一般在主入口运行文件当中
if __name__ == "__main__":
    print("你好")
由这段代码来运行判断这个文件到底是不是主运行文件
如果不是主运行文件
那么 if __name__ == "__main__": 
    当成调试的入口



# 开发包命名规范  PEP8规范
# 命名规范 类的命名要使用驼峰命名法：单词的首字母要大写
class  Web()：
class  MyWeb()：
 除了类以外，其他命名像模块、包、变量、函数、方法等都需要使用小蛇命名法：单词之间用下划线隔开，单词的首字母要小写

 def index(self):
 def my_index(self):
 
#  导入规范
  第一块（最上边）要导入的是系统自带的一些模块
  import os

  第二块要导入的是三方的一些模块
  import flask

  三方的模块的意思是需要我们进行单独的安装以后才能使用
  pip install flask


  第三模块要导入的是我们自己写的一些模块


'''

#   注释
'''
文档注释
'''
# 断行规范

'''
代码会写很长很长，所以要断行规范
def index(a,
          n,
          c):


'''
# 空格规范
'''
a=10
a= 10

'''









SQL通用语法
    1可以单行或者多行，以分号结尾
    2使用空格/缩进来增强语句的可读性
    3mysql不区分大小写，关键字和标识符建议使用大写
    4注释
        单行注释：--注释内容或#注释内容
        多行注释：/*注释内容*/
sql分类
    ddl：数据定义语言
    dml：数据操作语言
    dcl：数据控制语言（创建用户，控制数据库访问权限）
    dql：数据查询语言
DDL
    查询所有数据库：show databases;
    查询当前数据库：select database();

    创建数据库：create database [if not exists] 数据库名[default charset 字符集]【collate 字符集排序规则】;    字符集默认值：utf8mb4  字符集排序规则默认值：utf8mb4_unicode_ci
    删除数据库：drop database [if exists] 数据库名;
    使用数据库：use 数据库名;

    查询当前数据库所有表 ：show tables;
    查询表结构：desc 表名;
    查询指定表的建表语句：show create table 表名;

    表的创建
    create table [if not exists] 表名(
        字段1  字段1类型 [COMMENT 字段1注释],
        字段2  字段2类型 [COMMENT 字段2注释],
        字段3  字段3类型 [COMMENT 字段3注释],
        ...
        字段n  字段n类型 [COMMENT 字段n注释]
        <!-- {...}为可选参数，最后一个字段后面没有逗号 -->
    )[COMMENT 表注释];
  

    mysql数据类型
        数据类型
        ![alt text](image.png)
            年龄
                tinyint unsigned 无符号整数，范围0-255，占用1字节
                tinyint signed 有符号整数，范围-32768-32760，占用1字节
        字符串类型
        ![alt text](image-1.png)
            char 定长字符串 （不管多少字符串都占用设定的长度，未占用的字符用空格补位）----性能好
            varchar 变长字符串（设定长度为最大，根据具体的长度自己调整）----性能较差
        日期时间类型
        ![alt text](image-2.png)
     

    表修改
        添加字段
            alter table 表名 add 字段名 字段类型（长度） [COMMENT 字段注释][约束];    
        修改字段数据类型
            alter table 表名 modify 字段名 新数据类型（长度）;
        修改字段名和字段类型
            alter table 表名 change 旧字段名 新字段名 新数据类型（长度）[COMMENT 字段注释][约束];
        删除字段
            alter table 表名 drop 字段名;
        修改表名
            alter table 表名 rename to 新表名;
        删除表（全部删除）
            drop table [if exists] 表名;
        删除指定表，并重新创建该表（删除表中的所有数据，但是表结构不被删除）
            truncate table 表名;


DML：数据操作语言  对数据库中表的数据记录进行增删改操作
    添加数据
        给指定的字段添加数据
                insert into 表名(字段1,字段2,字段3,...) values(值1,值2,值3,...);
        给所有字段添加数据
                insert into 表名 values(值1,值2,值3,...);
        批量添加数据
                insert into 表名(字段1,字段2,字段3,...) values(值1,值2,值3,...),(值1,值2,值3,...),(值1,值2,值3,...);
                insert into 表名values(值1,值2,值3,...),(值1,值2,值3,...),(值1,值2,值3,...);
        注意：
            插入数据时，指定的字段顺序需要与值的顺序一致
            字符串和日期型数据应该包含在引号中
            插入的数据大小，应该在字段的规定范围内
            插入多条数据时，每个值之间用逗号“,”隔开
    修改数据
        update 表名 set 字段1=值1,字段2=值2,字段3=值3,... [where 条件];
        注意：修改语句的条件可以有，也可以没有，如果没有条件，默认修改所有数据
    删除数据
        delete from 表名 [where 条件];
        注意：删除语句的条件可以有，也可以没有，如果没有条件，默认删除整张表数据
             delete语句不能删除某一个字段的值（可以使用update语句更新），只能删除整行数据
DQL：数据查询语言  对数据库中表的数据记录进行查询操作

    基本查询
        查询多个字段
            select 字段1,字段2,字段3,... from 表名;
        查询所有字段
            select * from 表名;
        设置别名
            select 字段1 as 新字段名,字段2 as 新字段名,字段3 as 新字段名,... from 表名;

        去除重复记录
            select distinct 字段1,字段2,字段3,... from 表名;
    条件查询
        
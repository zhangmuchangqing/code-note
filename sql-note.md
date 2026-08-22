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

    创建数据库：create database [if not exists] 数据库名[default charset 字符集][collate 字符集排序规则];    字符集默认值：utf8mb4  字符集排序规则默认值：utf8mb4_unicode_ci
    删除数据库：drop database [if exists] 数据库名;
    使用数据库：use 数据库名;

    查询当前数据库所有表 ：show tables;
    查询表结构：desc 表名;
    查询指定表的建表语句：show create table 表名;(查看mysql语言)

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
                tinyint signed 有符号整数，范围-128-127，占用1字节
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
                insert into 表名values(值1,值2,值3,...),(值1,值2,值3,...),(值1,值2,值3,...);（按顺序插入）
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
        select 字段列表 from 表名 where 条件;
            条件
                1.比较运算符
                    = 等于
                    <> 不等于
                    > 大于
                    < 小于
                    >=大于等于
                    <= 小于等于
                    between...and... 在某个范围之间的值（含最小值和最大值）between之后为最小值，and之后为最大值
                    in（） 在in之后的列表中的值，多选一
                    like 模糊查询 （_匹配单个字符，%匹配多个任意字符，[ ]匹配方括号中的任意字符，[^ ]匹配任意字符）
                    is null  空值
              2.逻辑运算符
                    and 或&&  且
                    or 或||  或
                    not 或!  非
    聚合函数：将一列数据作为一个整体，进行纵向计算
        1.常见聚合函数
            sum() 求和
            avg() 求平均值
            max() 求最大值
            min() 求最小值
            count() 统计数量
        2.语法
            select 聚合函数(字段列表（列名）) from 表名 where 条件;
            注意：聚合函数不能对空值进行计算
    分组查询
        1.语法
            select 字段列表 from 表名[where 条件] group by 字段列表（列名）[having 条件];
                    where和having的区别
                        执行时机不同：where是分组之前进行过滤，不满足where条件，不参与分组；而having是分组之后对结果进行过滤
                        判断条件不同：where不能对聚合函数进行判，而having可以 
                    注意：
                    执行顺序：where->聚合函数->having
                    分组之后，查询的字段一般为聚合函数和分组字段查询其他字段无任何意义
    排序查询
        1.语法
            select 字段列表 from 表名[where 条件] order by 字段1 排序方式1,字段2 排序方式2,...;
        2.排序规则
            asc 升序（默认排序方式）
            desc 降序
        3.注意
            如果多字段排序，当第一个字段相同时，才会根据第二个字段进行排序
    分页查询
        1.语法（）
            select 字段列表 from 表名 limit 起始索引,查询记录数;
            注意：
                起始索引从0开始，起始索引=（查询索引（页码）-1）*每页显示记录数
                分页查询是数据库的方言，不同数据库有不同的实现，mysql中是limit
                如果查询的是第一页数据，起始索引可以省略，直接简写为limit 查询记录数
  
        编写顺序：seleect 字段列表 from 表名where 条件列表 group by 字段列表（列名）[having 分组条件]order by 排序字段列表（列名）[排序方式] limit 起始索引,查询记录数（分页参数）;


        执行顺序：from 表名 where 条件列表 group by （分组）字段列表（列名）[having 分组条件]select字段列表 order by 排序字段列表（列名） limit 起始索引,查询记录数（分页参数）





DCL （dba人员使用）
    数据控制语言  对数据库用户、访问权限的管理
    1.用户管理
            查询用户
                   use mysql
                   select * from user;
            创建用户
                   create user ‘用户名’@‘主机名’ identified by ‘密码’;
                    主机名：当前主机localhost 任意主机%
            修改密码
                   alter user ‘用户名’@‘主机名’ identified where mysql_native_password by ‘新密码’;
            删除用户
                   drop user ‘用户名’@‘主机名’;
    2.权限控制
            all，allprivileges 所有权限
            select 查询权限
            insert 插入权限
            update 更新权限
            delete 删除权限
            alter 改表权限
            drop 删除数据库/表/视图权限
            create 创建数据库/表权限

                重点
                查询权限（）
                    show grants for ‘用户名’@‘主机名’;
                授予权限（）
                    grant 权限列表 on 数据库名.表名（所有：*.*） to ‘用户名’@‘主机名’;
                撤销权限（）
                    revoke 权限列表 on 数据库名.表名（所有：*.*） from ‘用户名’@‘主机名’;
                注意：
                    多个权限之间，使用逗号隔开
                    授权时，数据库名和表名可以省略或者写为*.*，表示对所有数据库和所有表进行授权



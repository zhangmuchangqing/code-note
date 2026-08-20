函数：是指一段可以直接被另一段程序调用的程序或者代码
字符串函数
    concat(字符串1,字符串2,字符串3,...) 拼接n个字符串
    lower(字符串)：将字符串转换为小写
    upper(字符串)：将字符串转换为大写
    lpad(字符串,长度,填充字符)：在字符串左侧填充指定字符，直到字符串长度达到指定长度
    rpad(字符串,长度,填充字符)：在字符串右侧填充指定字符，直到字符串长度达到指定长度
    trim(字符串)：删除字符串首尾的空格
    substring(字符串,起始位置,长度)：返回从字符串起始位置开始的len长度的字符串
    语法  ：select 函数(参数)   
数值函数
    ceil(数值)：向上取整
    floor(数值)：向下取整
    mod(x,y)：返回x除以y的余数，也称为取模运算（取余数）
    rand()：返回一个0~1之间的随机数
    round(x,y)：求参数x的四舍五入值，保留y位小数
     语法  ：select 函数(参数)   
    案例：生成一个六位的验证码
    select lpad(round(rand()*1000000,0),'6','0') 
日期函数
    curdate()：返回当前日期
    curtime()：返回当前时间
    now()：返回当前日期和时间
    year(data)：获得指定data的年份
    month(data)：获得指定data的月份
    day(data)：获得指定data的日期
    date_add（data，interval expr type）：将n天添加到指定data中
    datediff（data1,data2）：计算data1和data2之间的天数
    语法  ：select 函数(参数)   
流程函数：可以在sql语句中实现条件删选
     if（value，t，f）如果value为true，返回t，否则返回f
     ifnull（value1，value2）：如果value1不为为空，返回value1，否则返回value2
     case when [value]then [result] else [result] end：如果value（范围）为true，返回result，否则返回default默认值
     case[expr] when [value]then [result] else [result] end 如果expr的值等于value，返回result，否则返回default默认值
    语法  ：select 函数(参数)   
    



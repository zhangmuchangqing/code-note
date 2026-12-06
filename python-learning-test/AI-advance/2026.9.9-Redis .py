'''
创建连接
导包
import redis
r = redis.Redis(
    host = "用户名"
    port ="端口"
    password = "密码"
    db = "Redis 数据库的编号"
    # Redis 服务器默认提供 16 个独立的数据库
    # （编号从 0 到 15），它们之间数据相互隔离


创建连接池
import redis
pool = redis.ConnectionPool(
    host = "用户名"
    port ="端口"
    password = "密码"
    db = "Redis 数据库的编号"
    # 连接池的大小
    max_connections = 数量


创建与关闭连接
 从连接池中获取连接，不必关闭，垃圾回收的时候。
 连接会自动被归还到连接池

# 删除引用，释放连接
 r = redis.Redis(connection_pool=pool)
 # 删除引用，释放连接
 del r
 

 
 操作指令-字符串
 set key value  设置键值对
 get key  获取键值对
 del key  删除键值对
 keys *  获取所有键值对
 scan  分页获取键值对
 info  获取数据库信息

#  案例演示
import redis

# 连接 Redis（decode_responses=True 让返回值为字符串而非字节）
r = redis.Redis(
    host='localhost',
    port=6379,
    db=0,
    decode_responses=True
)

# ========== 基础操作 ==========
r.set('name', 'Alice')
print(r.get('name').decode("utf-8"))      # Alice
r.delete('name')

# ========== 批量操作 ==========
r.mset({'k1': 'v1', 'k2': 'v2', 'k3': 'v3'})

# ========== 安全遍历所有键 ==========
print("所有键：")
for key in r.scan_iter(count=100):
    print(key)

# ========== 查看服务器信息 ==========
info = r.info('memory')
print(f"已用内存: {info['used_memory_human']}")

# 关闭连接
del r

# EXPIRE key seconds  —  设置键在 60 秒后过期
r.expire('code', 60)
# 删除数据库内容
r.delete("key","value")


操作指令-列表
rpush key value  向列表头添加元素
lpop key  从列表头弹出元素
lrange key start end  获取列表范围内的元素

# 操作指令-集合
sadd key member  向集合添加元素
srem key member  从集合移除元素
smembers key  获取集合所有元素
zadd key member score (字典格式) 向有序集合添加元素
zincrby key member delta  增加有序集合元素的分数
zrevrange key start end  获取有序集合范围内的元素，按分数从高到低排序



# 操作指令  哈希表
hset key field value  设置哈希表字段值
hmset key field value  设置多个哈希表字段值
hdel key field  删除哈希表字段
hexists key field  检查哈希表字段是否存在   
hgetall key  获取哈希表所有字段值对







redis 事务函数
 redis模块中pipeline(管道)的方式想Redis服务器传递批处理命令和执行事务
#  创建管道对象
 pipeline = r.pipeline()
# 监视事务
pipeline.watch(key1, key2)
# 开启事务
pipeline.multi()
# 对redis的增删改查
pipeline.set('name', 'Alice')
pipeline.get('name')
pipeline.delete('name')
# 提交事务
pipeline.execute()
# 关闭事务 （关键）
pipeline.reset()













 
 
 
 
 
 















 
'''

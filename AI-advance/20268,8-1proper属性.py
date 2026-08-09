"""
生成器的应用---数据迭代器dataloader的封装

# 案例：批量生成个词


"""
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











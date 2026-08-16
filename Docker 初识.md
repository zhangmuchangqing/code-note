docker打包好的程序包（镜像）可以运行在任何linux系统上
docker和虚拟机的区别
    docker是一个系统进程，虚拟机是在操作系统中的操作系统
    docker 体积小，启动速度快，性能好； 虚拟机 体积大，启动速度慢，性能一般
docker 架构  是一个cs架构（服务端：docker守护进程，负责处理Docker指令管理镜像和容器；客户端通过命令或RestAPI向Docker服务端发送指令，可以在本地或者远程向服务端发送指令）
    镜像（只读） Docker将应用程序及其依赖打包打包成一个文件
    容器   镜像中的的应用程序运行后形成的进程就是容器，只是Docker会给容器做隔离，对外不可以见
dockerhub 是一个镜像仓库，用户可以上传自己的镜像，也可以从仓库中下载镜像
Docker 安装 按网上教程
Docker 基本操作
    镜像相关命令
        镜像名称一般分两部分组成：[repository]:[tag]  (未指明标签名时，默认取latest（最新版）标签)   仓库名/标签名
        命令   查看镜像相关命令（docker --help ）

            docker build    构建镜像
            docker images   查看本地镜像
            docker pull     从服务端中拉取镜像
            docker rmi      删除本地镜像
            docker push     推送镜像到服务端
            docker save     保存镜像为一个压缩包
            docker load     从压缩包中加载镜像
    容器相关命令
        
            docker run     运行容器 （--name 容器名  -p 容器端口:主机端口（端口映射） -d（后台运行） ）
            docker ps       查看所有运行的容器及状态            docker pause    暂停容器
            docker unpause  恢复容器
            docker stop     停止容器
            docker start     启动容器
            docker logs      查看容器日志     -f 可以持续查看日志
            docker exec      进入容器执行命令
                 -it 可以交互式进入容器 name（容器名）bush   终端   sed -i 文件名（替换文件中的内容）
            docker rm       删除指定容器

            docker volume   查看所有数据卷  create 创建数据卷  inspect 显示一个或多个数据卷的信息
                                          ls    列出所有数据卷 prune 删除所有未使用的数据卷
                                          rm 删除指定数据卷
                                          以上命令后面都要跟数据卷的名字
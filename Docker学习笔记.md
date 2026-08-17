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
        
            docker run     运行容器 （--name 容器名  -p 容器端口:主机端口（端口映射） -d（后台运行）
                            -v 数据卷名:容器目录（基于数据卷挂载）/宿主机文件：容器内文件/宿主机目录：容器内目录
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
                                          以上命令后面都要跟数据卷
    创建容器挂载到数据卷
        docker run\        创建并运行这个数据卷
        --name 容器名\
        -v html:/root/html\ 把html数据卷挂载到容器的/root/html这个目录中
        -p 8080:80\ 把把宿主机的8080端口映射到容器内的80端口
        镜像名\
        



<!-- 自定义docker镜像  基于dockerfile -->
镜像的结构   
    入口：镜像运行入口，一般是程序启动的脚本和参数
    层：在基础镜的基础上添加安装包、依赖、配置等，每次操作都形成新的一层
    基础镜像：应用依赖的系统函数库、环境、配置、文件
Dockerfile  镜像构建文件
    FROM 指定基础镜像
    ENV  设置环境变量（一般为一个键值对）
    copy 拷贝本地文件到镜像的指定目录中
    run 执行linux的shell命令，一般是安装过程的命令
    expose 指定容器运行时监听的端口，是给镜像使用者看的
    ENTRYPOINT 镜像中应用的启动命令，容器运行时调用









DockerCompose
    可以基于Compose文件帮我们快速的部署分布式应用，而无需手动一个个创建和运行容器
    Compose文件：是一个文本文件，通过指定定义集群中的每个容器如何运行

    安装
        网上资料
相关指令
    docker-compose up -d  启动compose文件中定义的容器
    docker-compose down  停止compose文件中定义的容器
    docker-compose ps  查看compose文件中定义的容器状态  
    docker-compose logs  查看所有compose文件中定义的容器日志



Dockerhub 镜像仓库
    分为公共仓库（Doccker Hub）和私有仓库


构建私有仓库
    基于docker registry 构建私有仓库

    简化版 (无图形化界面)
        docker run -d  \
              --restart=always \
              --name registry \
              -p 5000:5000 \
              -v registry:/var/lib/registry \
              registry
    带有图形化界面 
    version 1.0
    services:
        registry:
            image: registry
            volumes:
                - registry:/var/lib/registry
    ui:
        image: joxit/docker-registry-ui:static
        ports:
            - 8080:80
        environment:
            - REGISTRY_URL=http://registry:5000
            - REGISTRY_TITLE=仓库名字
        depends_on:
            - registry

在进行上述的仓库创建之前要配置Docker信任地址，否则会报错



在私有镜像仓库推送或拉取镜像
推送前必须要重命名镜像标签
    docker tag 原始名字：版本 新名字（仓库地址：镜像名：版本）
    docker push 新镜像名:标签
    docker pull 新镜像名:标签

  

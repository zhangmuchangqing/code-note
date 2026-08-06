window.COMMAND_DATA = {
  "categories": [
    {
      "id": "g_config",
      "name": "仓库与配置",
      "group": "git"
    },
    {
      "id": "g_commit",
      "name": "暂存与提交",
      "group": "git"
    },
    {
      "id": "g_view",
      "name": "查看与比较",
      "group": "git"
    },
    {
      "id": "g_branch",
      "name": "分支与合并",
      "group": "git"
    },
    {
      "id": "g_remote",
      "name": "远程协作",
      "group": "git"
    },
    {
      "id": "g_undo",
      "name": "撤销与重置",
      "group": "git"
    },
    {
      "id": "g_patch",
      "name": "补丁与邮件",
      "group": "git"
    },
    {
      "id": "g_debug",
      "name": "调试",
      "group": "git"
    },
    {
      "id": "g_maint",
      "name": "维护",
      "group": "git"
    },
    {
      "id": "g_other",
      "name": "脚本与其他",
      "group": "git"
    },
    {
      "id": "g_plumb",
      "name": "底层命令 plumbing",
      "group": "git"
    },
    {
      "id": "g_adv",
      "name": "进阶工作流",
      "group": "git"
    },
    {
      "id": "g_transport",
      "name": "传输与服务",
      "group": "git"
    }
  ],
  "commands": [
    {
      "name": "git init",
      "category": "g_config",
      "description": "在当前目录初始化一个新的 Git 仓库（生成 .git），开始版本管理。",
      "keywords": [
        "初始化",
        "仓库",
        "git init"
      ],
      "examples": [
        {
          "cmd": "git init",
          "desc": "当前目录建仓库"
        },
        {
          "cmd": "git init --bare",
          "desc": "建裸仓库（服务端）"
        }
      ],
      "frequency": "高",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "--bare",
          "default": "关闭",
          "desc": "创建裸仓库（无工作区），用作远程中心仓库。本地开发无需此选项。"
        },
        {
          "flag": "--initial-branch=<分支>, -b <分支>",
          "default": "随配置",
          "desc": "指定初始分支名（如 main）；旧版默认 master，新仓库建议显式指定。"
        },
        {
          "flag": "--object-format=<格式>",
          "default": "sha1",
          "desc": "指定对象哈希算法（sha1/sha256）。新建后难以更改，影响所有提交指纹，慎选。"
        },
        {
          "flag": "-q, --quiet",
          "default": "关闭",
          "desc": "只输出错误，抑制初始化提示。"
        },
        {
          "flag": "（目录）",
          "default": "当前目录",
          "desc": "在指定目录而非当前目录初始化仓库。"
        }
      ],
      "sample": {
        "output": "$ git init\nInitialized empty Git repository in /home/user/project/.git/\n$ ls -a | grep .git\n.git",
        "explain": "在当前目录创建 .git 仓库(Initialized empty)；`ls -a` 可见新增 .git 目录，此后该目录纳入版本控制。"
      }
    },
    {
      "name": "git clone",
      "category": "g_config",
      "description": "把远程仓库完整复制到本地，含历史与分支，是参与项目的第一步。",
      "keywords": [
        "克隆",
        "git clone"
      ],
      "examples": [
        {
          "cmd": "git clone url",
          "desc": "克隆到同名目录"
        },
        {
          "cmd": "git clone -b dev url",
          "desc": "克隆指定分支"
        }
      ],
      "frequency": "高",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<仓库> [<目录>]",
          "default": "无",
          "desc": "源地址与可选目标目录；不填目录则用仓库名。"
        },
        {
          "flag": "--depth <深度>",
          "default": "无",
          "desc": "浅克隆，仅取最近 N 个提交。CI/临时查看省空间，但无法回溯完整历史。"
        },
        {
          "flag": "-b <分支>, --branch=<分支>",
          "default": "HEAD",
          "desc": "克隆后检出的分支，而非默认 HEAD 指向的分支。"
        },
        {
          "flag": "--single-branch",
          "default": "关闭",
          "desc": "只克隆指定分支（配合 -b），显著减小体积。"
        },
        {
          "flag": "--recursive / --recurse-submodules",
          "default": "关闭",
          "desc": "一并初始化并拉取子模块，否则子模块目录为空。"
        },
        {
          "flag": "--mirror",
          "default": "关闭",
          "desc": "创建镜像仓库（含全部引用，含远程分支），用于备份迁移。"
        },
        {
          "flag": "-n, --no-checkout",
          "default": "关闭",
          "desc": "克隆但不检出工作区文件。"
        }
      ],
      "sample": {
        "output": "$ git clone https://github.com/user/repo.git\nCloning into 'repo'...\nremote: Enumerating objects: 120, done.\nReceiving objects: 100% (120/120), done.",
        "explain": "从远程 URL 克隆整个仓库到本地 repo/ 目录；显示枚举与接收对象进度，完成后得到完整仓库(含历史)。"
      }
    },
    {
      "name": "git config",
      "category": "g_config",
      "description": "读取或写入 Git 配置（用户、别名、行为等），--global 影响所有仓库。",
      "keywords": [
        "配置",
        "git config"
      ],
      "examples": [
        {
          "cmd": "git config --global user.name 'x'",
          "desc": "设用户名"
        },
        {
          "cmd": "git config --global user.email 'x@x.com'",
          "desc": "设邮箱"
        },
        {
          "cmd": "git config --list",
          "desc": "查看当前生效配置"
        },
        {
          "cmd": "git config --global alias.st status",
          "desc": "设别名（git st = git status）"
        },
        {
          "cmd": "git config --global color.ui auto",
          "desc": "命令输出自动着色"
        },
        {
          "cmd": "git config --global core.editor vi",
          "desc": "设默认编辑器"
        }
      ],
      "frequency": "高",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "--global",
          "default": "关闭",
          "desc": "写入用户级 ~/.gitconfig，对当前用户所有仓库生效。"
        },
        {
          "flag": "--local",
          "default": "开启（默认）",
          "desc": "写入当前仓库 .git/config，仅对当前仓库生效。"
        },
        {
          "flag": "--system",
          "default": "关闭",
          "desc": "写入系统级配置，影响所有用户，需管理员权限。"
        },
        {
          "flag": "-l, --list",
          "default": "无",
          "desc": "列出当前生效的全部配置项。"
        },
        {
          "flag": "--get <键>",
          "default": "无",
          "desc": "读取某配置项的值。"
        },
        {
          "flag": "--unset <键>",
          "default": "无",
          "desc": "删除某配置项；多值键配合 --unset-all 清空。"
        },
        {
          "flag": "-e, --edit",
          "default": "无",
          "desc": "用编辑器打开配置文件直接编辑。"
        },
        {
          "flag": "--add",
          "default": "关闭",
          "desc": "为同名键追加一个值，用于多值配置（如 remote.pushurl）。"
        }
      ],
      "sample": {
        "output": "$ git config --global user.name \"Alice\"\n$ git config --global user.email \"alice@example.com\"\n$ git config --list | grep user\nuser.name=Alice\nuser.email=alice@example.com",
        "explain": "`git config --global` 设置全局用户名/邮箱(提交者身份)；`--list` 查看，缺这两项会无法提交。"
      }
    },
    {
      "name": "git help",
      "category": "g_config",
      "description": "查看命令手册，git help <命令> 打开对应文档，忘了用法时查。",
      "keywords": [
        "帮助",
        "git help"
      ],
      "examples": [
        {
          "cmd": "git help commit",
          "desc": "看 commit 手册"
        }
      ],
      "frequency": "中",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<命令>",
          "default": "无",
          "desc": "查看指定命令的手册页。"
        },
        {
          "flag": "-a, --all",
          "default": "关闭",
          "desc": "列出所有可用命令与手册。"
        },
        {
          "flag": "-g, --guides",
          "default": "关闭",
          "desc": "列出指南文档（概念性说明）。"
        },
        {
          "flag": "-w, --web",
          "default": "关闭",
          "desc": "在浏览器打开 HTML 版手册，需本地已生成。"
        }
      ],
      "sample": {
        "output": "$ git help commit\n(打开 git-commit 手册页)\n$ git help -a | head\navailable git commands... add commit clone",
        "explain": "`git help <cmd>` 查某命令手册(man 页)；`-a` 列出全部可用子命令，适合回忆命令名。"
      }
    },
    {
      "name": "git var",
      "category": "g_config",
      "description": "显示 Git 内部变量（如作者身份、编辑器）的解析值。",
      "keywords": [
        "变量",
        "git var"
      ],
      "examples": [
        {
          "cmd": "git var GIT_AUTHOR_IDENT",
          "desc": "看作者身份"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git var GIT_COMMITTER_IDENT\nAlice <alice@example.com> 1722748800 +0800",
        "explain": "`git var` 显示 Git 内部变量求值结果；此处输出提交者身份(名<邮箱> 时间戳 时区)，排查身份配置用。"
      }
    },
    {
      "name": "git version",
      "category": "g_config",
      "description": "打印 Git 版本号，排查兼容性或环境问题。",
      "keywords": [
        "版本",
        "git version"
      ],
      "examples": [
        {
          "cmd": "git version",
          "desc": "查看 git 版本"
        }
      ],
      "frequency": "低",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git version\ngit version 2.40.0",
        "explain": "打印 Git 客户端版本号；确认特性支持或排错时先看版本。"
      }
    },
    {
      "name": "git bugreport",
      "category": "g_config",
      "description": "生成一份含环境信息的缺陷报告模板，用于反馈 Git 自身 bug。",
      "keywords": [
        "缺陷报告",
        "git bugreport"
      ],
      "examples": [
        {
          "cmd": "git bugreport",
          "desc": "生成环境报告"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git bugreport\n(生成 git-bugreport-<日期>.txt 模板供填写)",
        "explain": "交互生成 bug 报告模板文件，内含环境信息，便于向 Git 社区报问题。"
      }
    },
    {
      "name": "git status",
      "category": "g_commit",
      "description": "查看工作区与暂存区的状态：哪些已改、哪些待提交，操作前必看。",
      "keywords": [
        "状态",
        "git status"
      ],
      "examples": [
        {
          "cmd": "git status",
          "desc": "看改动"
        },
        {
          "cmd": "git status -s",
          "desc": "紧凑状态"
        }
      ],
      "frequency": "高",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "-s, --short",
          "default": "关闭",
          "desc": "精简输出，用两列状态码（XY 文件名）表示文件状态。"
        },
        {
          "flag": "-b, --branch",
          "default": "开启（short 默认）",
          "desc": "简短模式下额外显示分支名与上游跟踪状态。"
        },
        {
          "flag": "--porcelain[=<版本>]",
          "default": "v1",
          "desc": "机器可解析的稳定输出，适合脚本；固定版本号避免行为漂移。"
        },
        {
          "flag": "--ignored",
          "default": "关闭",
          "desc": "同时列出被 .gitignore 忽略的文件。"
        },
        {
          "flag": "-u <模式>, --untracked-files=<模式>",
          "default": "all",
          "desc": "控制未跟踪文件显示粒度：no 不显示、normal 仅顶层、all 含子目录。"
        }
      ],
      "sample": {
        "output": "$ git status\nOn branch main\nChanges to be committed:\n  new file:   app.js\nChanges not staged for commit:\n  modified:   index.html",
        "explain": "显示工作区状态：On branch main；`Changes to be committed` 是已暂存待提交，`Changes not staged` 是已改未暂存。据此决定 add/commit。"
      }
    },
    {
      "name": "git add",
      "category": "g_commit",
      "description": "把改动加入暂存区，准备提交；可指定文件、目录或用 -p 逐块选择。",
      "keywords": [
        "暂存",
        "git add"
      ],
      "examples": [
        {
          "cmd": "git add .",
          "desc": "暂存全部"
        },
        {
          "cmd": "git add -p",
          "desc": "交互暂存"
        }
      ],
      "frequency": "高",
      "difficulty": "入门",
      "pitfalls": "add . 会暂存所有，含敏感文件，注意 .gitignore",
      "compare": null,
      "options": [
        {
          "flag": "<路径>...",
          "default": "无",
          "desc": "指定加入暂存区的文件或目录。"
        },
        {
          "flag": "-A, --all",
          "default": "关闭",
          "desc": "暂存所有变更（含新增、修改与删除），范围覆盖整个仓库。"
        },
        {
          "flag": "-p, --patch",
          "default": "关闭",
          "desc": "交互式逐块选择要暂存的改动，便于拆分提交。"
        },
        {
          "flag": "-u, --update",
          "default": "关闭",
          "desc": "只暂存已跟踪文件的修改与删除，不含新增文件。"
        },
        {
          "flag": "-f, --force",
          "default": "关闭",
          "desc": "强制添加被 .gitignore 忽略的文件（谨慎，可能误加密钥）。"
        },
        {
          "flag": "-n, --dry-run",
          "default": "关闭",
          "desc": "只显示将被添加的文件，不实际改动暂存区。"
        }
      ],
      "sample": {
        "output": "$ git add index.html app.js\n$ git status -s\nA  app.js\n M index.html\n$ git add -A",
        "explain": "`git add` 把文件改动纳入暂存区；`status -s` 中 A=已加、M=已改。`-A` 暂存全部改动(含删改)。"
      }
    },
    {
      "name": "git commit",
      "category": "g_commit",
      "description": "把暂存区的改动保存为一个提交（快照），-m 附说明；-a 可自动暂存已跟踪文件的改动。提交说明应清晰描述本次改动（如『修复登录校验』）。",
      "keywords": [
        "提交",
        "git commit"
      ],
      "examples": [
        {
          "cmd": "git commit -m 'msg'",
          "desc": "提交并附说明"
        },
        {
          "cmd": "git commit -a -m 'msg'",
          "desc": "自动暂存已跟踪文件后提交"
        },
        {
          "cmd": "git commit --amend",
          "desc": "修改上次提交（改说明或补内容）"
        }
      ],
      "frequency": "高",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "-m <信息>, --message=<信息>",
          "default": "无",
          "desc": "直接提供提交说明，跳过编辑器。"
        },
        {
          "flag": "-a, --all",
          "default": "关闭",
          "desc": "自动暂存已跟踪文件的修改再提交（不含新增文件）。"
        },
        {
          "flag": "--amend",
          "default": "关闭",
          "desc": "修改最近一次提交（可改说明或补内容）。已推送则属危险历史改写，勿对共享分支使用。"
        },
        {
          "flag": "--no-edit",
          "default": "关闭",
          "desc": "改写提交但沿用原说明，常配合 --amend。"
        },
        {
          "flag": "-v, --verbose",
          "default": "关闭",
          "desc": "在编辑器中显示本次改动差异，便于确认。"
        },
        {
          "flag": "--allow-empty",
          "default": "关闭",
          "desc": "允许空提交（无改动），常用于触发钩子或打标记。"
        },
        {
          "flag": "-S, --gpg-sign",
          "default": "关闭",
          "desc": "用 GPG 对提交签名，需已配置 signingkey。"
        },
        {
          "flag": "--author=<作者>",
          "default": "无",
          "desc": "指定提交作者（姓名 <邮箱>），覆盖当前用户配置。"
        }
      ],
      "sample": {
        "output": "$ git commit -m \"feat: add login page\"\n[main 3a1b2c4] feat: add login page\n 1 file changed, 12 insertions(+)",
        "explain": "`-m` 指定提交说明；输出新提交短哈希 3a1b2c4、改动文件数与增删行数。提交即生成版本快照。"
      }
    },
    {
      "name": "git rm",
      "category": "g_commit",
      "description": "从工作区与暂存区同时删除文件，并登记删除到下次提交。",
      "keywords": [
        "删除",
        "git rm"
      ],
      "examples": [
        {
          "cmd": "git rm f.txt",
          "desc": "删文件并暂存删除"
        },
        {
          "cmd": "git rm --cached f.txt",
          "desc": "停止跟踪但保留工作区文件"
        }
      ],
      "frequency": "中",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<文件>...",
          "default": "无",
          "desc": "从工作区与暂存区同时删除。"
        },
        {
          "flag": "--cached",
          "default": "关闭",
          "desc": "仅从暂存区移除、保留工作区文件，用于停止跟踪但留本地（如误加的密钥）。"
        },
        {
          "flag": "-r",
          "default": "关闭",
          "desc": "递归删除目录。"
        },
        {
          "flag": "-f, --force",
          "default": "关闭",
          "desc": "强制删除尚未暂存、会丢失改动的已跟踪文件。"
        },
        {
          "flag": "-n, --dry-run",
          "default": "关闭",
          "desc": "只显示将被删除的文件。"
        }
      ],
      "sample": {
        "output": "$ git rm old.js\nrm 'old.js'\n$ git status -s\nD  old.js",
        "explain": "`git rm` 同时删除工作区文件并暂存删除；status 显示 D(已删待提交)。仅删工作区用 `rm` 后 `git add`。"
      }
    },
    {
      "name": "git mv",
      "category": "g_commit",
      "description": "移动或重命名文件，Git 会识别为改名并自动暂存。",
      "keywords": [
        "移动",
        "git mv"
      ],
      "examples": [
        {
          "cmd": "git mv a.txt b.txt",
          "desc": "重命名"
        }
      ],
      "frequency": "中",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<源> <目标>",
          "default": "无",
          "desc": "移动或重命名文件，Git 自动记录为改名并暂存。"
        },
        {
          "flag": "-f, --force",
          "default": "关闭",
          "desc": "覆盖目标位置已存在的文件。"
        },
        {
          "flag": "-n, --dry-run",
          "default": "关闭",
          "desc": "只显示将执行的操作。"
        }
      ],
      "sample": {
        "output": "$ git mv a.js src/a.js\n$ git status -s\nR  a.js -> src/a.js",
        "explain": "`git mv` 移动/重命名并暂存；status 以 R 标记重命名(保留历史关联)，优于手动 mv+add。"
      }
    },
    {
      "name": "git clean",
      "category": "g_commit",
      "description": "删除未跟踪的文件/目录，-f 才真正删（默认只提示），清理构建产物。",
      "keywords": [
        "清理",
        "git clean"
      ],
      "examples": [
        {
          "cmd": "git clean -fd",
          "desc": "删未跟踪文件/目录"
        },
        {
          "cmd": "git clean -n",
          "desc": "预览"
        }
      ],
      "frequency": "中",
      "difficulty": "日常",
      "pitfalls": "-fd 不可恢复，先 -n 预览",
      "compare": null,
      "options": [
        {
          "flag": "-f, --force",
          "default": "关闭",
          "desc": "实际删除未跟踪文件；默认不加此项是空跑提示（安全保护）。"
        },
        {
          "flag": "-d",
          "default": "关闭",
          "desc": "同时删除未跟踪的目录。"
        },
        {
          "flag": "-x",
          "default": "关闭",
          "desc": "也删除被 .gitignore 忽略的文件，可能清掉构建产物，慎用。"
        },
        {
          "flag": "-n, --dry-run",
          "default": "开启（默认）",
          "desc": "默认只列出将被清除的文件，需 -f 才真正删除。"
        },
        {
          "flag": "-i, --interactive",
          "default": "关闭",
          "desc": "交互式逐项选择要清理的内容。"
        }
      ],
      "sample": {
        "output": "$ git clean -n\nWould remove debug.log\n$ git clean -f\nRemoving debug.log",
        "explain": "`git clean -n` 预览将被删除的未跟踪文件；`-f` 真正删除(危险，不可恢复)。`-d` 含未跟踪目录。"
      }
    },
    {
      "name": "git stage",
      "category": "g_commit",
      "description": "git add 的别名，把改动放入暂存区，语义更直观。",
      "keywords": [
        "暂存",
        "git stage"
      ],
      "examples": [
        {
          "cmd": "git stage .",
          "desc": "同 add"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": "git stage 是 git add 的别名",
      "options": null,
      "sample": {
        "output": "$ git stage *.py\n$ git status -s\nA  main.py\nA  util.py",
        "explain": "`git stage` 是 `git add` 的同义别名，把改动加入暂存区；输出显示多个 .py 已暂存。"
      }
    },
    {
      "name": "git log",
      "category": "g_view",
      "description": "查看提交历史，--oneline 一行、--graph 看拓扑、可加范围过滤。",
      "keywords": [
        "历史",
        "git log"
      ],
      "examples": [
        {
          "cmd": "git log",
          "desc": "默认历史"
        },
        {
          "cmd": "git log --oneline --graph --all",
          "desc": "一行+拓扑图看全部分支"
        },
        {
          "cmd": "git log --stat",
          "desc": "显示每次提交改动的文件与增删行"
        },
        {
          "cmd": "git log --author='Name'",
          "desc": "按作者筛选提交"
        },
        {
          "cmd": "git log --grep='关键词'",
          "desc": "在提交说明中搜索"
        },
        {
          "cmd": "git log --follow <文件>",
          "desc": "追踪文件改名前的历史"
        },
        {
          "cmd": "git log -5",
          "desc": "只显示最近 5 条"
        }
      ],
      "frequency": "高",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "-n <数量>",
          "default": "无",
          "desc": "只显示最近 N 条提交。"
        },
        {
          "flag": "--oneline",
          "default": "关闭",
          "desc": "每条提交压成一行（短哈希+说明），便于概览。"
        },
        {
          "flag": "--graph",
          "default": "关闭",
          "desc": "用 ASCII 图展示分支合并拓扑。"
        },
        {
          "flag": "--all",
          "default": "关闭",
          "desc": "显示所有分支的提交，而非仅当前分支。"
        },
        {
          "flag": "--stat",
          "default": "关闭",
          "desc": "显示每次提交改动的文件与增删行数。"
        },
        {
          "flag": "-p, --patch",
          "default": "关闭",
          "desc": "显示提交引入的具体差异。"
        },
        {
          "flag": "--author=<作者>",
          "default": "无",
          "desc": "按提交者姓名/邮箱筛选。"
        },
        {
          "flag": "--since=<时间> / --until=<时间>",
          "default": "无",
          "desc": "按日期区间筛选，如 --since=\"1 week ago\"。"
        },
        {
          "flag": "--grep=<模式>",
          "default": "无",
          "desc": "在提交说明中搜索关键词。"
        },
        {
          "flag": "--follow",
          "default": "关闭",
          "desc": "追踪文件改名前的历史，配合 <文件> 使用。"
        },
        {
          "flag": "--decorate",
          "default": "关闭",
          "desc": "在提交旁显示所属分支/标签名，常与 --oneline --graph 配合。"
        },
        {
          "flag": "-- <文件>",
          "default": "无",
          "desc": "只显示涉及某文件的提交，需放在范围参数之后。"
        },
        {
          "flag": "--pretty=<格式>",
          "default": "medium",
          "desc": "自定义输出格式；--pretty=format:'%h %s' 可精确控制字段。"
        }
      ],
      "sample": {
        "output": "$ git log --oneline -3\n3a1b2c4 feat: add login page\n8f2d1a0 fix: header style\n1c9e8b7 init project",
        "explain": "`git log` 显示提交历史；`--oneline` 单行精简，每行=短哈希+说明。可加 `--graph --all` 看分支图。"
      }
    },
    {
      "name": "git show",
      "category": "g_view",
      "description": "显示某次提交（或对象）的内容与差异，默认看 HEAD。",
      "keywords": [
        "显示",
        "git show"
      ],
      "examples": [
        {
          "cmd": "git show",
          "desc": "看最近提交"
        },
        {
          "cmd": "git show <sha>",
          "desc": "看某提交内容与差异"
        },
        {
          "cmd": "git show <sha> --stat",
          "desc": "看改动文件与增删行"
        }
      ],
      "frequency": "高",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<对象>",
          "default": "HEAD",
          "desc": "显示提交/标签/对象的内容与差异，默认 HEAD。"
        },
        {
          "flag": "<提交>:<路径>",
          "default": "无",
          "desc": "显示某次提交中某文件的内容（只读查看历史版本）。"
        },
        {
          "flag": "--stat",
          "default": "关闭",
          "desc": "显示改动统计。"
        },
        {
          "flag": "-s, --no-patch",
          "default": "关闭",
          "desc": "只显示提交元信息（作者、时间、说明），不显示差异。"
        },
        {
          "flag": "--pretty=<格式>",
          "default": "medium",
          "desc": "自定义输出格式。"
        }
      ],
      "sample": {
        "output": "$ git show 3a1b2c4\ncommit 3a1b2c4...\nAuthor: Alice <alice@example.com>\nDate:   2026-08-04\n    feat: add login page\ndiff --git a/app.js b/app.js\n+ console.log('login')",
        "explain": "`git show <commit>` 显示该次提交的元信息+完整 diff；便于查看某次改动的具体内容。"
      }
    },
    {
      "name": "git diff",
      "category": "g_view",
      "description": "比较工作区/暂存区/提交之间的差异，定位具体改动。",
      "keywords": [
        "差异",
        "git diff"
      ],
      "examples": [
        {
          "cmd": "git diff",
          "desc": "工作区 vs 暂存区"
        },
        {
          "cmd": "git diff --staged",
          "desc": "暂存区 vs 上次提交"
        },
        {
          "cmd": "git diff HEAD",
          "desc": "工作区 vs 上次提交（含暂存）"
        },
        {
          "cmd": "git diff --cached",
          "desc": "--staged 的别名"
        }
      ],
      "frequency": "高",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "（无参数）",
          "default": "工作区 vs 暂存区",
          "desc": "显示未暂存的工作区改动。"
        },
        {
          "flag": "--cached, --staged",
          "default": "关闭",
          "desc": "显示已暂存未提交的改动（对比 HEAD）。"
        },
        {
          "flag": "<提交A> <提交B>",
          "default": "无",
          "desc": "比较两个提交之间的差异。"
        },
        {
          "flag": "<分支A>...<分支B>",
          "default": "无",
          "desc": "显示两分支分叉以来各自独有的改动。"
        },
        {
          "flag": "--stat",
          "default": "关闭",
          "desc": "以统计方式（文件+增删行）展示差异。"
        },
        {
          "flag": "--name-only",
          "default": "关闭",
          "desc": "只列出发生变化的文件路径。"
        },
        {
          "flag": "--word-diff",
          "default": "关闭",
          "desc": "按词而非按行展示差异，适合 prose/文档。"
        },
        {
          "flag": "-w, --ignore-all-space",
          "default": "关闭",
          "desc": "忽略空白变化，避免无关差异。"
        }
      ],
      "sample": {
        "output": "$ git diff\ndiff --git a/index.html b/index.html\n-index.html\n+<title>New</title>",
        "explain": "`git diff` 显示**工作区 vs 暂存区**的差异；`git diff --cached` 看暂存区 vs 上次提交。`+` 新增、`-` 删除。"
      }
    },
    {
      "name": "git blame",
      "category": "g_view",
      "description": "逐行标注每行最后由谁、在哪个提交修改，追溯责任与动机。",
      "keywords": [
        "溯源",
        "git blame"
      ],
      "examples": [
        {
          "cmd": "git blame f.txt",
          "desc": "看每行作者"
        }
      ],
      "frequency": "中",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<文件>",
          "default": "无",
          "desc": "逐行标注每行最后修改的提交、作者与时间。"
        },
        {
          "flag": "-L <起>,<止>",
          "default": "无",
          "desc": "限定标注的行范围（如 -L 10,20）。"
        },
        {
          "flag": "-C",
          "default": "关闭",
          "desc": "检测跨文件移动/复制的代码来源，定位真实作者。"
        },
        {
          "flag": "-w",
          "default": "关闭",
          "desc": "忽略空白改动，避免误判作者。"
        },
        {
          "flag": "--show-email",
          "default": "关闭",
          "desc": "显示作者邮箱而非姓名。"
        }
      ],
      "sample": {
        "output": "$ git blame -L 5,7 app.js\n3a1b2c4 (Alice 2026-08-04 1) function f() {\n3a1b2c4 (Alice 2026-08-04 2)   return 1;\n8f2d1a0 (Bob   2026-08-03 3) }",
        "explain": "`git blame -L 5,7` 逐行标注第 5-7 行是谁、何时、哪次提交写的；追溯\"谁改了这行\"利器。"
      }
    },
    {
      "name": "git grep",
      "category": "g_view",
      "description": "在仓库历史与跟踪文件中搜索内容，比系统 grep 更懂 Git。",
      "keywords": [
        "搜索",
        "git grep"
      ],
      "examples": [
        {
          "cmd": "git grep 'func'",
          "desc": "在版本库搜"
        }
      ],
      "frequency": "中",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<模式>",
          "default": "无",
          "desc": "在跟踪文件内容中搜索（默认搜索工作区）。"
        },
        {
          "flag": "-n, --line-number",
          "default": "开启（默认）",
          "desc": "显示匹配的行号。"
        },
        {
          "flag": "-i, --ignore-case",
          "default": "关闭",
          "desc": "忽略大小写。"
        },
        {
          "flag": "-v, --invert-match",
          "default": "关闭",
          "desc": "只显示不匹配的行。"
        },
        {
          "flag": "-l, --files-with-matches",
          "default": "关闭",
          "desc": "只列出含匹配的文件名。"
        },
        {
          "flag": "-e <模式>",
          "default": "无",
          "desc": "指定多个模式时逐个传入，可组合 -e A -e B。"
        },
        {
          "flag": "--color",
          "default": "随终端",
          "desc": "高亮匹配文本。"
        }
      ],
      "sample": {
        "output": "$ git grep -n 'TODO' -- '*.py'\napp/main.py:12:    # TODO refactor\nutil/helper.py:45:    # TODO add test",
        "explain": "`git grep` 在**版本库内**搜索(不搜未跟踪文件)，`-n` 带行号，`-- '*.py'` 限定类型；比系统 grep 更贴合仓库。"
      }
    },
    {
      "name": "git shortlog",
      "category": "g_view",
      "description": "按作者汇总提交数，-sn 看各人贡献量。",
      "keywords": [
        "汇总",
        "git shortlog"
      ],
      "examples": [
        {
          "cmd": "git shortlog -sn",
          "desc": "各作者提交数"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git shortlog -sne\n    12  Alice <alice@example.com>\n     5  Bob <bob@example.com>",
        "explain": "`git shortlog -sne` 按作者汇总提交数(s 计数、n 按提交数排序、e 显示邮箱)；看团队贡献分布。"
      }
    },
    {
      "name": "git describe",
      "category": "g_view",
      "description": "用最近的标签与距离描述某次提交，发布版本号常用。",
      "keywords": [
        "描述",
        "git describe"
      ],
      "examples": [
        {
          "cmd": "git describe --tags",
          "desc": "最近标签+偏移"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git describe --tags\nv1.2.0-3-g3a1b2c4",
        "explain": "`git describe --tags` 用最近的标签+领先提交数+短哈希描述当前提交(如 v1.2.0 后第3个提交)；生成可读版本号。"
      }
    },
    {
      "name": "git reflog",
      "category": "g_view",
      "description": "记录 HEAD 与引用的变动，可找回误删/误改的提交（救命命令）。",
      "keywords": [
        "引用日志",
        "git reflog"
      ],
      "examples": [
        {
          "cmd": "git reflog",
          "desc": "看 HEAD 变动历史"
        },
        {
          "cmd": "git reflog main",
          "desc": "看 main 分支的变动"
        },
        {
          "cmd": "git reflog --all",
          "desc": "看所有引用的变动"
        }
      ],
      "frequency": "中",
      "difficulty": "进阶",
      "pitfalls": "误删提交可用 reflog 找回对应哈希后用 reset 恢复",
      "compare": null,
      "options": [
        {
          "flag": "<引用>",
          "default": "HEAD",
          "desc": "查看 HEAD 的变动记录，可定位误删/误改的提交以恢复。"
        },
        {
          "flag": "show <引用>",
          "default": "无",
          "desc": "显示某引用（如分支名）的变更历史。"
        },
        {
          "flag": "expire",
          "default": "关闭",
          "desc": "清除过期的 reflog 条目（默认保留 90 天）。"
        },
        {
          "flag": "delete <引用@>{n}",
          "default": "无",
          "desc": "手动删除某条 reflog 记录。"
        },
        {
          "flag": "--all",
          "default": "关闭",
          "desc": "显示所有引用（分支/标签/远程）的 reflog。"
        }
      ],
      "sample": {
        "output": "$ git reflog -3\n3a1b2c4 HEAD@{0}: commit: feat: add login page\n8f2d1a0 HEAD@{1}: checkout: moving from dev to main\n1c9e8b7 HEAD@{2}: commit: init project",
        "explain": "`git reflog` 记录 HEAD 的每一次移动(提交/切换/重置)；**找回误删提交**的救命绳，可 `git reset --hard HEAD@{n}` 回退。"
      }
    },
    {
      "name": "git whatchanged",
      "category": "g_view",
      "description": "显示每次提交改动的文件列表，-p 附带差异。",
      "keywords": [
        "改动",
        "git whatchanged"
      ],
      "examples": [
        {
          "cmd": "git whatchanged -p",
          "desc": "类 log 加补丁"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": "类似 git log 但侧重文件列表",
      "options": null,
      "sample": {
        "output": "$ git whatchanged --oneline -2\n3a1b2c4 feat: add login page\n:000000 100644 0000000... a/app.js (A)\n8f2d1a0 fix: header\n:100644 100644 b1..c2  index.html (M)",
        "explain": "`git whatchanged` 以\"提交 + 受影响的文件及状态(A新增/M修改/D删除)\"形式展示历史；类似 log 但聚焦文件变更。"
      }
    },
    {
      "name": "git difftool",
      "category": "g_view",
      "description": "用配置的外部对比工具（GUI）查看 diff，比纯文本更直观。",
      "keywords": [
        "外部对比",
        "difftool",
        "vimdiff",
        "meld"
      ],
      "examples": [
        {
          "cmd": "git difftool",
          "desc": "用工具看工作区与暂存差异"
        },
        {
          "cmd": "git difftool HEAD~1",
          "desc": "对比上一次提交"
        }
      ],
      "frequency": "中",
      "difficulty": "日常",
      "pitfalls": "需先配置 diff.tool（git config --global diff.tool vimdiff）；可视为图形化的 git diff",
      "compare": null,
      "options": [
        {
          "flag": "<参数>",
          "default": "同 git diff",
          "desc": "接受与 git diff 相同的比较范围参数。"
        },
        {
          "flag": "-d, --dir-diff",
          "default": "关闭",
          "desc": "以目录方式整体对比，便于在外部工具中浏览。"
        },
        {
          "flag": "-t <工具>, --tool=<工具>",
          "default": "随配置",
          "desc": "指定外部对比工具（vimdiff/Code/Beyond Compare 等）。"
        },
        {
          "flag": "-y, --no-prompt",
          "default": "关闭",
          "desc": "跳过逐个确认直接打开工具。"
        }
      ],
      "sample": {
        "output": "$ git difftool\n(启动配置的可视化对比工具如 vimdiff 比对改动)",
        "explain": "`git difftool` 用图形/外部对比工具(如 vimdiff、meld)替代纯文本 diff，直观比对工作区改动。"
      }
    },
    {
      "name": "git branch",
      "category": "g_branch",
      "description": "列出/创建/删除分支，-d 删已合并分支，-m 重命名。常见约定：从 main 切出 feature 分支开发，经 PR 合回主分支。",
      "keywords": [
        "分支",
        "git branch"
      ],
      "examples": [
        {
          "cmd": "git branch",
          "desc": "列本地分支（* 为当前）"
        },
        {
          "cmd": "git branch feat",
          "desc": "从当前提交创建 feat 分支"
        },
        {
          "cmd": "git branch -d feat",
          "desc": "删已合并分支"
        },
        {
          "cmd": "git branch -D feat",
          "desc": "强制删未合并分支"
        },
        {
          "cmd": "git branch --sort=-committerdate",
          "desc": "按最近提交排序列出"
        }
      ],
      "frequency": "高",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<分支>",
          "default": "无",
          "desc": "创建新分支（不切换）。"
        },
        {
          "flag": "-d, --delete",
          "default": "关闭",
          "desc": "删除已合并的分支；-D 强制删除未合并分支（会丢历史）。"
        },
        {
          "flag": "-m, --move",
          "default": "关闭",
          "desc": "重命名当前分支；-M 覆盖已存在的同名分支。"
        },
        {
          "flag": "-a, --all",
          "default": "关闭",
          "desc": "列出本地与远程分支。"
        },
        {
          "flag": "-r, --remotes",
          "default": "关闭",
          "desc": "只列出远程跟踪分支。"
        },
        {
          "flag": "-v, --verbose",
          "default": "关闭",
          "desc": "显示各分支最新提交的主题。"
        },
        {
          "flag": "--merged / --no-merged",
          "default": "关闭",
          "desc": "筛选已/尚未合并到当前分支的分支。"
        },
        {
          "flag": "--sort=<键>",
          "default": "关闭",
          "desc": "按指定字段排序，如 --sort=-committerdate 按最近提交时间倒序。"
        },
        {
          "flag": "-u <上游>, --set-upstream-to",
          "default": "无",
          "desc": "设置本地分支跟踪的远程上游（如 origin/main）。"
        }
      ],
      "sample": {
        "output": "$ git branch\n  dev\n* main\n$ git branch feature-x\n$ git branch -d dev",
        "explain": "`git branch` 列出本地分支(`*` 为当前)；`feature-x` 新建分支；`-d dev` 删除已合并分支。"
      }
    },
    {
      "name": "git switch",
      "category": "g_branch",
      "description": "切换或创建分支（现代写法），比 checkout 语义清晰。",
      "keywords": [
        "切换分支",
        "git switch"
      ],
      "examples": [
        {
          "cmd": "git switch main",
          "desc": "切换"
        },
        {
          "cmd": "git switch -c feat",
          "desc": "新建并切换"
        }
      ],
      "frequency": "高",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": "switch 专用于分支（2.23+），比 checkout 清晰",
      "options": [
        {
          "flag": "<分支>",
          "default": "无",
          "desc": "切换到已存在的分支（现代写法，取代 checkout）。"
        },
        {
          "flag": "-c <分支>, --create=<分支>",
          "default": "无",
          "desc": "创建并切换到新分支。"
        },
        {
          "flag": "-C <分支>",
          "default": "无",
          "desc": "强制创建（覆盖同名分支）并切换。"
        },
        {
          "flag": "-",
          "default": "无",
          "desc": "切换回上一个分支。"
        },
        {
          "flag": "--detach",
          "default": "关闭",
          "desc": "切到某提交进入游离 HEAD 状态（临时查看旧版本）。"
        }
      ],
      "sample": {
        "output": "$ git switch dev\nSwitched to branch 'dev'\n$ git switch -c hotfix\nSwitched to a new branch 'hotfix'",
        "explain": "`git switch dev` 切换分支；`-c hotfix` 新建并切换。比 checkout 语义更清晰(只管分支切换)。"
      }
    },
    {
      "name": "git checkout",
      "category": "g_branch",
      "description": "切换分支或恢复文件（旧式），现代建议用 switch/restore 替代。",
      "keywords": [
        "检出",
        "撤销改动",
        "git checkout"
      ],
      "examples": [
        {
          "cmd": "git checkout main",
          "desc": "切分支"
        },
        {
          "cmd": "git checkout -- f.txt",
          "desc": "丢弃工作区改动"
        },
        {
          "cmd": "git checkout <commit> -- f.txt",
          "desc": "从某历史版本恢复文件"
        }
      ],
      "frequency": "高",
      "difficulty": "日常",
      "pitfalls": "checkout 身兼切分支与恢复文件，易混淆；恢复文件建议用 restore，切分支用 switch",
      "compare": "checkout 身兼切换分支与恢复文件两职，易混淆；新版拆为 switch（切分支）与 restore（恢复文件），语义更清晰。",
      "options": [
        {
          "flag": "<分支>",
          "default": "无",
          "desc": "切换分支（旧式写法，建议改用 git switch）。"
        },
        {
          "flag": "<文件>...",
          "default": "无",
          "desc": "用暂存区版本覆盖工作区文件，会丢弃未保存改动，慎用。"
        },
        {
          "flag": "-b <分支>",
          "default": "无",
          "desc": "创建并切换分支（旧式，建议改用 switch -c）。"
        },
        {
          "flag": "-- <文件>",
          "default": "无",
          "desc": "明确区分分支名与文件路径，避免歧义。"
        },
        {
          "flag": "<提交> -- <文件>",
          "default": "无",
          "desc": "从某历史提交恢复指定文件到工作区。"
        }
      ],
      "sample": {
        "output": "$ git checkout main\nSwitched to branch 'main'\n$ git checkout -b feature\nSwitched to a new branch 'feature'\n$ git checkout -- index.html",
        "explain": "`git checkout` 多用途：切分支、`-b` 新建、`<file>` 丢弃工作区改动还原文件(危险)。现代建议 switch/restore 替代。"
      }
    },
    {
      "name": "git merge",
      "category": "g_branch",
      "description": "把另一分支的改动合并进当前分支。--no-ff 保留合并点便于回溯，--squash 压成单次提交保持历史整洁，--ff-only 仅快进。",
      "keywords": [
        "合并",
        "git merge"
      ],
      "examples": [
        {
          "cmd": "git merge feat",
          "desc": "合并 feat 到当前分支"
        },
        {
          "cmd": "git merge --no-ff feat",
          "desc": "强制生成合并提交，保留拓扑"
        },
        {
          "cmd": "git merge --squash feat",
          "desc": "压成单次提交再手动 commit"
        }
      ],
      "frequency": "高",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": "merge 保留完整历史并生成合并提交（--no-ff 强制）；rebase 把提交重排成线性历史更整洁，但改写历史，慎用于公共分支。",
      "options": [
        {
          "flag": "<分支>",
          "default": "无",
          "desc": "将指定分支合并进当前分支。"
        },
        {
          "flag": "--no-ff",
          "default": "关闭",
          "desc": "强制生成合并提交，保留分支拓扑，便于回溯。"
        },
        {
          "flag": "--ff-only",
          "default": "关闭",
          "desc": "仅允许快进合并，否则中止，保持线性历史。"
        },
        {
          "flag": "--squash",
          "default": "关闭",
          "desc": "把多次提交压缩为一次再提交，历史更整洁但丢失细节。"
        },
        {
          "flag": "-m <信息>",
          "default": "无",
          "desc": "为合并提交指定说明（必要时）。"
        },
        {
          "flag": "--abort",
          "default": "无",
          "desc": "中止进行中的合并，恢复到合并前状态。"
        }
      ],
      "sample": {
        "output": "$ git merge feature\nUpdating 8f2d1a0..3a1b2c4\nFast-forward\n index.html | 2 +-\n 1 file changed",
        "explain": "`git merge feature` 把 feature 合并进当前分支；Fast-forward 表示可直接快进(无分叉)；有冲突会标记并暂停。"
      }
    },
    {
      "name": "git mergetool",
      "category": "g_branch",
      "description": "对冲突文件启动外部合并工具（如 vimdiff）辅助解决。",
      "keywords": [
        "解决冲突",
        "git mergetool"
      ],
      "examples": [
        {
          "cmd": "git mergetool",
          "desc": "启动合并工具"
        }
      ],
      "frequency": "中",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<文件>...",
          "default": "无",
          "desc": "对冲突文件启动外部合并工具。"
        },
        {
          "flag": "-t <工具>, --tool=<工具>",
          "default": "随配置",
          "desc": "指定合并工具（vimdiff/Code 等）。"
        },
        {
          "flag": "-y, --no-prompt",
          "default": "关闭",
          "desc": "跳过确认直接打开工具。"
        },
        {
          "flag": "--abort",
          "default": "无",
          "desc": "中止合并工具流程。"
        }
      ],
      "sample": {
        "output": "$ git mergetool\nMerging: index.html\n(打开 vimdiff 三方对比, 解决后保存退出)",
        "explain": "合并冲突时 `git mergetool` 调起可视化工具(如 vimdiff)逐文件解决冲突；解决后 `git add` 标记完成。"
      }
    },
    {
      "name": "git rebase",
      "category": "g_branch",
      "description": "把当前分支的提交重放到目标分支之后，得到线性历史（改写历史）。",
      "keywords": [
        "变基",
        "git rebase"
      ],
      "examples": [
        {
          "cmd": "git rebase main",
          "desc": "把当前变基到 main"
        },
        {
          "cmd": "git rebase -i HEAD~3",
          "desc": "交互整理"
        }
      ],
      "frequency": "中",
      "difficulty": "进阶",
      "pitfalls": "已推送的提交勿 rebase，会改写历史",
      "compare": "rebase 把当前分支提交接到目标之后得到线性历史；merge 保留分叉拓扑。想整洁用 rebase，想可追溯用 merge。",
      "options": [
        {
          "flag": "<上游>",
          "default": "无",
          "desc": "把当前分支的提交重放到上游之后，改写历史（勿对共享分支使用）。"
        },
        {
          "flag": "-i, --interactive",
          "default": "关闭",
          "desc": "交互式重排/合并/改写提交（整理本地历史）。"
        },
        {
          "flag": "--onto <新基>",
          "default": "无",
          "desc": "仅将指定区间的提交变基到新基线（复杂迁移用）。"
        },
        {
          "flag": "--continue",
          "default": "无",
          "desc": "解决冲突后继续变基。"
        },
        {
          "flag": "--abort",
          "default": "无",
          "desc": "中止变基，回退到开始前的状态。"
        },
        {
          "flag": "--skip",
          "default": "无",
          "desc": "跳过当前有冲突的提交。"
        },
        {
          "flag": "-x <命令>, --exec=<命令>",
          "default": "无",
          "desc": "每步重放后执行指定命令（如跑测试），验证历史正确。"
        }
      ],
      "sample": {
        "output": "$ git rebase main\nSuccessfully rebased and updated refs/heads/feature.\n$ git rebase -i HEAD~3",
        "explain": "`git rebase main` 把当前分支提交\"重放\"到 main 之上，得到线性历史；`-i` 交互改写最近 3 个提交(整理提交)。改写已推送历史需谨慎。"
      }
    },
    {
      "name": "git cherry-pick",
      "category": "g_branch",
      "description": "把指定的某个/几个提交复制到当前分支，选择性移植改动。",
      "keywords": [
        "遴选",
        "git cherry-pick"
      ],
      "examples": [
        {
          "cmd": "git cherry-pick <sha>",
          "desc": "复制到当前分支"
        }
      ],
      "frequency": "中",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<提交>...",
          "default": "无",
          "desc": "把指定提交引入的改动复制到当前分支（可一次多个）。"
        },
        {
          "flag": "-n, --no-commit",
          "default": "关闭",
          "desc": "应用改动但不自动提交，便于合并多笔后再统一提交。"
        },
        {
          "flag": "-x",
          "default": "关闭",
          "desc": "在提交说明中记录来源提交哈希，便于追溯。"
        },
        {
          "flag": "-e, --edit",
          "default": "关闭",
          "desc": "复制时允许编辑提交说明。"
        },
        {
          "flag": "--abort",
          "default": "无",
          "desc": "中止进行中的 cherry-pick。"
        },
        {
          "flag": "--continue",
          "default": "无",
          "desc": "解决冲突后继续。"
        }
      ],
      "sample": {
        "output": "$ git cherry-pick 8f2d1a0\n[feature 9c0d1e2] fix: header\n Date: 2026-08-03\n 1 file changed",
        "explain": "`git cherry-pick <commit>` 把某个已有提交的改动**复制**到当前分支；挑选个别提交而不合并整条分支。"
      }
    },
    {
      "name": "git tag",
      "category": "g_branch",
      "description": "打标签标记里程碑（如 v1.0），-a 附注标签含说明。",
      "keywords": [
        "标签",
        "git tag"
      ],
      "examples": [
        {
          "cmd": "git tag v1.0",
          "desc": "轻量标签指向当前提交"
        },
        {
          "cmd": "git tag -a v1.0 -m 'rel'",
          "desc": "附注标签含说明"
        },
        {
          "cmd": "git tag -l 'v*'",
          "desc": "列出匹配的标签"
        },
        {
          "cmd": "git tag -d v0.1",
          "desc": "删除本地标签"
        }
      ],
      "frequency": "中",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<标签>",
          "default": "无",
          "desc": "创建轻量标签，指向当前提交。"
        },
        {
          "flag": "-a <标签>, --annotate",
          "default": "关闭",
          "desc": "创建带说明与作者的附注标签（发布推荐）。"
        },
        {
          "flag": "-m <信息>",
          "default": "无",
          "desc": "为附注标签提供说明。"
        },
        {
          "flag": "-d <标签>, --delete",
          "default": "关闭",
          "desc": "删除本地标签。"
        },
        {
          "flag": "-l <模式>, --list",
          "default": "关闭",
          "desc": "列出匹配模式的标签。"
        },
        {
          "flag": "-n <行数>",
          "default": "关闭",
          "desc": "列出标签说明的前 N 行。"
        }
      ],
      "sample": {
        "output": "$ git tag v1.2.0\n$ git tag -a v1.2.0 -m \"release 1.2\"\n$ git tag\nv1.2.0",
        "explain": "`git tag v1.2.0` 打轻量标签；`-a -m` 打附注标签(带说明)。`git tag` 列出；发布里程碑用。"
      }
    },
    {
      "name": "git range-diff",
      "category": "g_branch",
      "description": "比较两个提交区间的差异，审查补丁改版很实用。",
      "keywords": [
        "区间差异",
        "git range-diff"
      ],
      "examples": [
        {
          "cmd": "git range-diff A..B C..D",
          "desc": "比较两区间"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git range-diff main~3..main feature~3..feature\n1:  3a1b2c4 = 9c0d1e2  feat: add login",
        "explain": "`git range-diff` 比较两个提交区间的差异(常用于 rebase 后核对是否一致)；`=` 表示两边提交等价。"
      }
    },
    {
      "name": "git merge-tree",
      "category": "g_branch",
      "description": "预览合并结果而不真正改动仓库，提前发现冲突。",
      "keywords": [
        "预览合并",
        "merge-tree",
        "冲突检测"
      ],
      "examples": [
        {
          "cmd": "git merge-tree --write-tree main feat",
          "desc": "计算合并树并报告冲突"
        },
        {
          "cmd": "git merge-tree main feat",
          "desc": "纯文本合并输出"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": "常用于 CI 检测能否无冲突合并；不修改工作区与提交历史",
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git merge-tree main feature\n<<<<<<< .base\n...三重冲突标记展示合并结果(不实际写入)",
        "explain": "`git merge-tree` **不实际合并**地计算两分支合并结果(用于钩子/预览)；输出含冲突标记供分析。"
      }
    },
    {
      "name": "git remote",
      "category": "g_remote",
      "description": "管理远程仓库（add/remove/rename/show），origin 通常是默认名。",
      "keywords": [
        "远程",
        "git remote"
      ],
      "examples": [
        {
          "cmd": "git remote add origin url",
          "desc": "加远程"
        },
        {
          "cmd": "git remote -v",
          "desc": "看远程"
        }
      ],
      "frequency": "高",
      "difficulty": "入门",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "add <名> <地址>",
          "default": "无",
          "desc": "添加远程仓库（如 origin）。"
        },
        {
          "flag": "-v, --verbose",
          "default": "关闭",
          "desc": "显示远程的 fetch/push 地址详情。"
        },
        {
          "flag": "show <名>",
          "default": "无",
          "desc": "显示某远程仓库的分支与跟踪信息。"
        },
        {
          "flag": "rename <旧> <新>",
          "default": "无",
          "desc": "重命名远程。"
        },
        {
          "flag": "remove <名> / rm <名>",
          "default": "无",
          "desc": "删除远程。"
        },
        {
          "flag": "set-url <名> <新地址>",
          "default": "无",
          "desc": "修改远程地址。"
        },
        {
          "flag": "prune <名>",
          "default": "关闭",
          "desc": "清理本地已不存在于远程的跟踪分支。"
        }
      ],
      "sample": {
        "output": "$ git remote -v\norigin  https://github.com/user/repo.git (fetch)\norigin  https://github.com/user/repo.git (push)\n$ git remote add upstream https://github.com/up/repo.git",
        "explain": "`git remote -v` 列出远程仓库及 URL；`add upstream` 增一个上游远程，用于同步原项目更新。"
      }
    },
    {
      "name": "git fetch",
      "category": "g_remote",
      "description": "从远程拉取最新提交与引用，不自动合并，安全查看他人进展。",
      "keywords": [
        "拉取",
        "git fetch"
      ],
      "examples": [
        {
          "cmd": "git fetch origin",
          "desc": "取远端全部更新"
        },
        {
          "cmd": "git fetch origin main",
          "desc": "只取 main 分支"
        },
        {
          "cmd": "git fetch -p",
          "desc": "同步删除过时远程分支"
        }
      ],
      "frequency": "高",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": "fetch 只拉取远程更新到本地引用，不改动工作区，安全；pull = fetch + 合并/变基，会直接改动当前分支。",
      "options": [
        {
          "flag": "<远程>",
          "default": "origin",
          "desc": "从远程拉取最新引用与对象（不合并，安全）。"
        },
        {
          "flag": "-a, --all",
          "default": "关闭",
          "desc": "从所有远程拉取。"
        },
        {
          "flag": "-p, --prune",
          "default": "关闭",
          "desc": "同步删除本地已失效的远程跟踪分支。"
        },
        {
          "flag": "--depth <深度>",
          "default": "无",
          "desc": "浅层获取，配合 CI 节省时间与空间。"
        },
        {
          "flag": "-t, --tags",
          "default": "关闭",
          "desc": "只获取标签。"
        },
        {
          "flag": "--dry-run",
          "default": "关闭",
          "desc": "只显示将要获取的更新。"
        }
      ],
      "sample": {
        "output": "$ git fetch origin\nremote: Enumerating objects: 15, done.\nFrom github.com:user/repo\n   8f2d1a0..3a1b2c4  main       -> origin/main",
        "explain": "`git fetch` 从远程拉取**最新对象但不动工作区**；origin/main 指针更新，可再 review 后合并。比 pull 更安全。"
      }
    },
    {
      "name": "git pull",
      "category": "g_remote",
      "description": "从远程拉取并合并到当前分支，等于 fetch + merge（或 rebase）。",
      "keywords": [
        "拉取合并",
        "git pull"
      ],
      "examples": [
        {
          "cmd": "git pull",
          "desc": "拉取并合并"
        },
        {
          "cmd": "git pull --rebase",
          "desc": "变基式拉取"
        }
      ],
      "frequency": "高",
      "difficulty": "日常",
      "pitfalls": "pull 等价于 fetch+merge；用 --rebase 减少合并提交",
      "compare": null,
      "options": [
        {
          "flag": "<远程> <分支>",
          "default": "origin/当前",
          "desc": "拉取并合并远程改动到当前分支。"
        },
        {
          "flag": "--rebase",
          "default": "关闭",
          "desc": "拉取后以变基方式整合，保持线性历史（常设为默认）。"
        },
        {
          "flag": "--ff-only",
          "default": "关闭",
          "desc": "仅快进，否则失败，作为安全策略防止意外合并。"
        },
        {
          "flag": "--autostash",
          "default": "关闭",
          "desc": "自动暂存未提交改动，合并后恢复，避免工作区不干净报错。"
        },
        {
          "flag": "--depth <深度>",
          "default": "无",
          "desc": "浅层拉取。"
        }
      ],
      "sample": {
        "output": "$ git pull origin main\nUpdating 8f2d1a0..3a1b2c4\nFast-forward\n index.html | 2 +-\n$ git pull --rebase",
        "explain": "`git pull` = fetch + merge，直接更新工作区分支；`--rebase` 改为 rebase 保持线性历史。可能触发冲突。"
      }
    },
    {
      "name": "git push",
      "category": "g_remote",
      "description": "把本地提交推送到远程，-u 建立上游跟踪关系。",
      "keywords": [
        "推送",
        "git push"
      ],
      "examples": [
        {
          "cmd": "git push -u origin main",
          "desc": "首次推送并关联上游"
        },
        {
          "cmd": "git push --tags",
          "desc": "推送全部本地标签"
        },
        {
          "cmd": "git push --force-with-lease",
          "desc": "安全强推（远程无他人新提交才覆盖）"
        }
      ],
      "frequency": "高",
      "difficulty": "日常",
      "pitfalls": "已推送的历史勿强推；必须时用 --force-with-lease，避免用 --force 覆盖他人提交；标签不会被自动推送，需 --tags",
      "compare": null,
      "options": [
        {
          "flag": "<远程> <分支>",
          "default": "origin/当前",
          "desc": "推送本地分支到远程。"
        },
        {
          "flag": "-u, --set-upstream",
          "default": "关闭",
          "desc": "推送并建立上游跟踪关系（首次推送常用）。"
        },
        {
          "flag": "-f, --force",
          "default": "关闭",
          "desc": "强制覆盖远程历史，他人已推送的提交会丢失，极为危险。"
        },
        {
          "flag": "--force-with-lease",
          "default": "关闭",
          "desc": "较安全的强制推送，仅当远程无他人新提交时才覆盖。"
        },
        {
          "flag": "--tags",
          "default": "关闭",
          "desc": "一并推送标签。"
        },
        {
          "flag": "--delete <分支>",
          "default": "无",
          "desc": "删除远程分支。"
        },
        {
          "flag": "--dry-run",
          "default": "关闭",
          "desc": "只显示将要推送的内容。"
        }
      ],
      "sample": {
        "output": "$ git push origin main\nEnumerating objects: 12, done.\nTo github.com:user/repo.git\n   8f2d1a0..3a1b2c4  main -> main\n$ git push -u origin feature",
        "explain": "`git push origin main` 把本地提交推到远程 main；`-u` 建立跟踪，之后可简写 `git push`。**已推送后勿用 --force 覆盖他人提交**。"
      }
    },
    {
      "name": "git submodule",
      "category": "g_remote",
      "description": "管理子模块，把另一个仓库作为当前仓库的子目录嵌入。",
      "keywords": [
        "子模块",
        "git submodule"
      ],
      "examples": [
        {
          "cmd": "git submodule add url lib",
          "desc": "加子模块"
        },
        {
          "cmd": "git submodule update --init",
          "desc": "初始化"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git submodule add https://github.com/x/lib lib\nCloning into 'lib'...\n$ git submodule update --init --recursive",
        "explain": "`git submodule add` 把另一仓库作为子模块挂入 lib/；`update --init --recursive` 拉取并初始化嵌套子模块。"
      }
    },
    {
      "name": "git worktree",
      "category": "g_remote",
      "description": "在独立目录检出同一仓库的另一分支，并行开发不互相干扰。",
      "keywords": [
        "工作树",
        "git worktree"
      ],
      "examples": [
        {
          "cmd": "git worktree add ../wt main",
          "desc": "另开一个分支目录"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git worktree add ../hotfix main\nPreparing worktree (checking out 'main')\n$ git worktree list\n/path/proj       abc123 [main]\n/path/hotfix     def456 [hotfix]",
        "explain": "`git worktree add` 在另一目录检出另一分支，多个工作区共享同一仓库；`list` 查看。避免频繁切换分支丢失改动。"
      }
    },
    {
      "name": "git bundle",
      "category": "g_remote",
      "description": "把仓库打包成单文件，便于离线或受限网络传递完整历史。",
      "keywords": [
        "打包",
        "git bundle"
      ],
      "examples": [
        {
          "cmd": "git bundle create r.bundle --all",
          "desc": "离线传输用"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git bundle create repo.bundle main\n$ git clone repo.bundle repo2",
        "explain": "`git bundle create` 把仓库打包成单文件(适合无网络传输)；对方 `clone` 该 .bundle 即可复原，离线分发用。"
      }
    },
    {
      "name": "git request-pull",
      "category": "g_remote",
      "description": "生成一段 pull request 说明文本，发给上游维护者。",
      "keywords": [
        "拉取请求",
        "git request-pull"
      ],
      "examples": [
        {
          "cmd": "git request-pull base origin",
          "desc": "生成说明"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git request-pull origin/main myfork feature\nThe following changes since commit 8f2d1a0:\n  feat: add login (3a1b2c4)\nare available in the git repository at:",
        "explain": "`git request-pull` 生成发给上游维护者的拉取请求摘要(基于某基线、指向你的 fork)；用于邮件式协作。"
      }
    },
    {
      "name": "git ls-remote",
      "category": "g_remote",
      "description": "列出远程仓库的分支/标签引用与哈希，确认远程状态。",
      "keywords": [
        "列出远程",
        "ls-remote",
        "查看分支",
        "查看标签"
      ],
      "examples": [
        {
          "cmd": "git ls-remote origin",
          "desc": "看远程分支与标签"
        },
        {
          "cmd": "git ls-remote --heads origin",
          "desc": "仅看分支"
        }
      ],
      "frequency": "中",
      "difficulty": "日常",
      "pitfalls": "不拉取数据即可查看远端有哪些分支/标签，便于确认远程状态",
      "compare": null,
      "options": [
        {
          "flag": "<远程>",
          "default": "无",
          "desc": "列出远程仓库的引用（分支/标签）与对应哈希。"
        },
        {
          "flag": "--heads",
          "default": "关闭",
          "desc": "只列出分支引用。"
        },
        {
          "flag": "--tags",
          "default": "关闭",
          "desc": "只列出标签引用。"
        },
        {
          "flag": "--refs",
          "default": "关闭",
          "desc": "只显示已打包的引用（不含符号引用）。"
        }
      ],
      "sample": {
        "output": "$ git ls-remote origin\n3a1b2c4...  HEAD\n3a1b2c4...  refs/heads/main\n8f2d1a0...  refs/tags/v1.2.0",
        "explain": "`git ls-remote` 列出远程仓库的引用(分支/标签及其哈希)而**不克隆**；快速查看远程有哪些分支/标签。"
      }
    },
    {
      "name": "git reset",
      "category": "g_undo",
      "description": "移动 HEAD 与暂存区，--soft 保留改动、--hard 彻底丢弃，危险。",
      "keywords": [
        "重置",
        "撤销提交",
        "git reset"
      ],
      "examples": [
        {
          "cmd": "git reset --soft HEAD~1",
          "desc": "撤提交留改动"
        },
        {
          "cmd": "git reset --mixed HEAD~1",
          "desc": "撤提交并取消暂存"
        },
        {
          "cmd": "git reset -- <file>",
          "desc": "仅把某文件移出暂存区"
        },
        {
          "cmd": "git reset --hard HEAD~1",
          "desc": "彻底丢弃工作区与暂存"
        }
      ],
      "frequency": "高",
      "difficulty": "日常",
      "pitfalls": "--hard 丢弃工作区改动，不可恢复；优先 --soft/--mixed；取消暂存单文件用 git reset -- <file>",
      "compare": "reset 移动 HEAD 并可改暂存区/工作区：--soft 只动指针保留改动，--mixed 取消暂存，--hard 全丢。恢复误删用 reflog。",
      "options": [
        {
          "flag": "--soft <提交>",
          "default": "无",
          "desc": "仅移动 HEAD，保留暂存区与工作区（撤销提交、保留改动）。"
        },
        {
          "flag": "--mixed <提交>",
          "default": "开启（默认）",
          "desc": "移动 HEAD 并重置暂存区，保留工作区改动（取消暂存）。"
        },
        {
          "flag": "--hard <提交>",
          "default": "关闭",
          "desc": "彻底重置到指定提交，工作区与暂存区改动全部丢弃，危险不可恢复。"
        },
        {
          "flag": "<文件>...",
          "default": "无",
          "desc": "仅把指定文件移出暂存区，不改动工作区（取消暂存单文件）。"
        },
        {
          "flag": "--keep <提交>",
          "default": "关闭",
          "desc": "尽量保留工作区改动，遇冲突则中止。"
        }
      ],
      "sample": {
        "output": "$ git reset --soft HEAD~1\n(最近提交撤回暂存区, 文件改动保留)\n$ git reset --hard HEAD~1\nHEAD is now at 8f2d1a0 fix: header",
        "explain": "`git reset` 移动分支指针：`--soft` 保留改动在暂存区、`--mixed`(默认) 留在工作区、`--hard` **丢弃改动**(危险)。"
      }
    },
    {
      "name": "git restore",
      "category": "g_undo",
      "description": "恢复工作区/暂存区文件（现代写法），取代旧式 checkout 文件。",
      "keywords": [
        "恢复",
        "撤销改动",
        "git restore"
      ],
      "examples": [
        {
          "cmd": "git restore --staged f",
          "desc": "移出暂存"
        },
        {
          "cmd": "git restore f",
          "desc": "丢弃工作区改动"
        },
        {
          "cmd": "git restore f --source <commit>",
          "desc": "从某历史版本恢复文件"
        }
      ],
      "frequency": "高",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": "restore 专用于恢复（2.23+），语义清晰",
      "options": [
        {
          "flag": "<文件>...",
          "default": "无",
          "desc": "用暂存区/指定来源恢复工作区文件（取代旧式 checkout 文件）。"
        },
        {
          "flag": "--staged",
          "default": "关闭",
          "desc": "仅把文件移出暂存区，不动工作区。"
        },
        {
          "flag": "--source=<提交>",
          "default": "HEAD",
          "desc": "指定恢复来源（如某历史提交或分支）。"
        },
        {
          "flag": "--worktree",
          "default": "开启（默认）",
          "desc": "恢复工作区文件。"
        },
        {
          "flag": "--staged --worktree",
          "default": "关闭",
          "desc": "同时重置暂存区与工作区（等同 reset --hard 针对单文件）。"
        }
      ],
      "sample": {
        "output": "$ git restore index.html\n(丢弃 index.html 工作区改动, 还原为上次提交)\n$ git restore --staged app.js",
        "explain": "`git restore <file>` 丢弃工作区改动；`--staged` 把文件移出暂存区(保留改动)。替代 checkout 的部分用途，语义清晰。"
      }
    },
    {
      "name": "git revert",
      "category": "g_undo",
      "description": "生成一个反向提交来抵消某次提交，不改写历史，可安全用于共享分支。",
      "keywords": [
        "撤销",
        "撤销提交",
        "git revert"
      ],
      "examples": [
        {
          "cmd": "git revert <sha>",
          "desc": "生成抵消提交"
        }
      ],
      "frequency": "中",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": "revert 不改历史，适合已推送；reset 改历史",
      "options": [
        {
          "flag": "<提交>...",
          "default": "无",
          "desc": "生成新提交以抵消指定提交的改动，不改写历史（可安全用于共享分支）。"
        },
        {
          "flag": "-n, --no-commit",
          "default": "关闭",
          "desc": "应用反向改动但不提交，便于连续撤销多笔后再统一提交。"
        },
        {
          "flag": "--no-edit",
          "default": "关闭",
          "desc": "使用默认说明直接提交。"
        },
        {
          "flag": "--abort",
          "default": "无",
          "desc": "中止进行中的 revert。"
        },
        {
          "flag": "--continue",
          "default": "无",
          "desc": "解决冲突后继续。"
        }
      ],
      "sample": {
        "output": "$ git revert 3a1b2c4\n[main 7b8c9d0] Revert \"feat: add login page\"\n$ git log --oneline -1\n7b8c9d0 Revert \"feat: add login page\" ",
        "explain": "`git revert <commit>` **新建一个反向提交**来抵消某次改动；不改写历史，对公共分支安全(优于 reset)。"
      }
    },
    {
      "name": "git stash",
      "category": "g_undo",
      "description": "把未提交的改动暂存起来，干净切换任务，之后可 pop/apply 恢复。",
      "keywords": [
        "暂存快照",
        "git stash"
      ],
      "examples": [
        {
          "cmd": "git stash push -m 'wip'",
          "desc": "暂存当前改动"
        },
        {
          "cmd": "git stash list",
          "desc": "列出所有暂存条目"
        },
        {
          "cmd": "git stash pop",
          "desc": "恢复最近暂存并删除"
        },
        {
          "cmd": "git stash drop",
          "desc": "删除最近一次暂存"
        }
      ],
      "frequency": "中",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "push [<说明>]",
          "default": "无",
          "desc": "暂存工作区与暂存区改动（可加说明便于区分）。"
        },
        {
          "flag": "list",
          "default": "无",
          "desc": "列出所有暂存条目。"
        },
        {
          "flag": "pop",
          "default": "无",
          "desc": "恢复最近一次暂存并删除该条目。"
        },
        {
          "flag": "apply [<条目>]",
          "default": "无",
          "desc": "恢复指定暂存但不删除，可重复应用。"
        },
        {
          "flag": "drop [<条目>]",
          "default": "无",
          "desc": "删除指定暂存条目。"
        },
        {
          "flag": "clear",
          "default": "无",
          "desc": "清空所有暂存。"
        },
        {
          "flag": "-u, --include-untracked",
          "default": "关闭",
          "desc": "一并暂存未跟踪文件。"
        },
        {
          "flag": "-a, --all",
          "default": "关闭",
          "desc": "连被忽略的文件也一并暂存。"
        }
      ],
      "sample": {
        "output": "$ git stash\nSaved working directory and index state WIP on main\n$ git stash list\nstash@{0}: WIP on main\n$ git stash pop",
        "explain": "`git stash` 暂存当前未提交改动(清理工作区)；`list` 查看；`pop` 恢复并删除栈顶暂存。临时切分支前好用。"
      }
    },
    {
      "name": "git format-patch",
      "category": "g_patch",
      "description": "把提交生成为邮件补丁文件，便于邮件列表提交代码。",
      "keywords": [
        "生成补丁",
        "git format-patch"
      ],
      "examples": [
        {
          "cmd": "git format-patch origin/main",
          "desc": "生成一系列 .patch"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git format-patch main..feature\n0001-feat-add-login.patch\n0002-fix-header.patch",
        "explain": "`git format-patch` 把提交区间生成为 .patch 邮件文件(含提交信息+diff)；适合邮件列表提交补丁。"
      }
    },
    {
      "name": "git am",
      "category": "g_patch",
      "description": "应用邮件补丁（git apply 的增强版），保留作者与提交说明。",
      "keywords": [
        "应用补丁",
        "git am"
      ],
      "examples": [
        {
          "cmd": "git am *.patch",
          "desc": "应用 mbox 补丁"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git am 0001-feat-add-login.patch\nApplying: feat: add login page",
        "explain": "`git am` 应用 format-patch 生成的补丁(保留原作者与提交信息)；邮件工作流接收补丁用。失败会提示冲突。"
      }
    },
    {
      "name": "git apply",
      "category": "g_patch",
      "description": "应用 diff 补丁到工作区，比 patch 更懂 Git 上下文。",
      "keywords": [
        "应用补丁",
        "git apply"
      ],
      "examples": [
        {
          "cmd": "git apply p.patch",
          "desc": "应用补丁"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": "apply 不动提交；am 会创建提交",
      "options": null,
      "sample": {
        "output": "$ git apply fix.patch\n(无输出即应用成功)\n$ git apply --check fix.patch",
        "explain": "`git apply` 应用普通 diff 补丁(不创建提交)；`--check` 只校验能否应用而不实际改动。比 am 底层。"
      }
    },
    {
      "name": "git send-email",
      "category": "g_patch",
      "description": "通过邮件发送补丁，参与上游开源项目评审流程。",
      "keywords": [
        "发送邮件",
        "git send-email"
      ],
      "examples": [
        {
          "cmd": "git send-email *.patch",
          "desc": "发到邮件列表"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git send-email --to dev@list 0001-*.patch\nOK. Log says: Sent 1 message(s)",
        "explain": "`git send-email` 直接把补丁邮件发送到指定地址；开源项目邮件贡献流程用。"
      }
    },
    {
      "name": "git imap-send",
      "category": "g_patch",
      "description": "经 IMAP 把补丁发到邮件草稿，便于在邮件客户端发出。",
      "keywords": [
        "IMAP发送",
        "git imap-send"
      ],
      "examples": [
        {
          "cmd": "git imap-send *.patch",
          "desc": "通过 IMAP 发送"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git imap-send *.patch\n(把补丁通过 IMAP 存入草稿箱待发送)",
        "explain": "`git imap-send` 经 IMAP 把补丁存入邮件草稿(再于客户端发送)；与 send-email 互补的邮件提交方式。"
      }
    },
    {
      "name": "git mailinfo",
      "category": "g_patch",
      "description": "从邮件补丁中提取提交说明与差异，am 的底层辅助。",
      "keywords": [
        "邮件信息",
        "git mailinfo"
      ],
      "examples": [
        {
          "cmd": "git mailinfo msg patch < m",
          "desc": "解析邮件"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git mailinfo msg patch < email.txt\n(从邮件原文拆分出提交说明 msg 与补丁 patch)",
        "explain": "`git mailinfo` 解析邮件原文，抽出提交信息与 diff 到文件；`am` 内部即调用它，处理收到的补丁邮件用。"
      }
    },
    {
      "name": "git bisect",
      "category": "g_debug",
      "description": "用二分法在大量提交中快速定位首次引入 bug 的那个提交。",
      "keywords": [
        "二分查找",
        "git bisect"
      ],
      "examples": [
        {
          "cmd": "git bisect start",
          "desc": "开始"
        },
        {
          "cmd": "git bisect bad/good <sha>",
          "desc": "标记"
        },
        {
          "cmd": "git bisect run ./test.sh",
          "desc": "自动"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git bisect start\n$ git bisect bad\n$ git bisect good 8f2d1a0\nBisecting: 3 revisions left to test after this\n(二分定位引入 bug 的提交)",
        "explain": "`git bisect` 二分查找：标记当前为 bad、某旧版为 good，Git 自动切到中间提交让你测试，逐轮缩小范围定位首个引入 bug 的提交。"
      }
    },
    {
      "name": "git gc",
      "category": "g_maint",
      "description": "垃圾回收，压缩对象、清理冗余，保持仓库轻快。",
      "keywords": [
        "垃圾回收",
        "git gc"
      ],
      "examples": [
        {
          "cmd": "git gc",
          "desc": "压缩对象"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git gc\nEnumerating objects: 312, done.\nWriting objects: 100% (312/312)\nTotal 312 (delta 80), reused 300 (delta 70)",
        "explain": "`git gc` 垃圾回收：压缩松散对象、打包、清理不可达对象；减小 .git 体积、提升性能。通常自动触发。"
      }
    },
    {
      "name": "git fsck",
      "category": "g_maint",
      "description": "检查对象库的完整性，发现损坏或不可达对象。",
      "keywords": [
        "检查",
        "git fsck"
      ],
      "examples": [
        {
          "cmd": "git fsck",
          "desc": "校验完整性"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git fsck --full\nChecking object directories: 100% (256/256)\ndangling commit 7b8c9d0\n$ git fsck --lost-found",
        "explain": "`git fsck` 检查仓库完整性(对象是否损坏)；dangling commit 可能是误删提交，`--lost-found` 找回。仓库健康体检。"
      }
    },
    {
      "name": "git prune",
      "category": "g_maint",
      "description": "删除不可达的悬空对象，释放空间（通常配合 gc）。",
      "keywords": [
        "清理",
        "git prune"
      ],
      "examples": [
        {
          "cmd": "git prune",
          "desc": "删悬空对象"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git prune -n\n(预览将被删除的不可达对象)\n$ git prune",
        "explain": "`git prune` 删除**不可达**的松散对象(无引用指向)；通常配合 gc 自动执行。`-n` 先预览。"
      }
    },
    {
      "name": "git repack",
      "category": "g_maint",
      "description": "把松散对象重新打包成 pack，优化存储与读取。",
      "keywords": [
        "重新打包",
        "git repack"
      ],
      "examples": [
        {
          "cmd": "git repack -ad",
          "desc": "打包并删冗余"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git repack -ad\n(把松散对象重新打包进 pack 文件并删冗余)",
        "explain": "`git repack -ad` 将对象重新打包、`-d` 删除被新包取代的旧包；精简存储，常由 gc 调用。"
      }
    },
    {
      "name": "git maintenance",
      "category": "g_maint",
      "description": "注册后台维护任务（gc/prefetch 等），自动保持仓库健康。",
      "keywords": [
        "维护",
        "git maintenance"
      ],
      "examples": [
        {
          "cmd": "git maintenance start",
          "desc": "开启定时维护"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git maintenance start\n(注册后台定时任务: prefetch/loose-objects/incremental-repack)\n$ git maintenance run --task=gc",
        "explain": "`git maintenance` 管理后台自动维护任务(预取、垃圾回收等)；`start` 注册定时，`run --task=gc` 立即跑某项。"
      }
    },
    {
      "name": "git count-objects",
      "category": "g_maint",
      "description": "统计对象数量与占用空间，看仓库膨胀情况。",
      "keywords": [
        "统计",
        "git count-objects"
      ],
      "examples": [
        {
          "cmd": "git count-objects -v",
          "desc": "详细统计"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git count-objects -vH\ncount: 12\nsize: 24.00 KiB\nin-pack: 300\npacks: 2",
        "explain": "`git count-objects -vH` 显示松散对象数/大小与已打包情况(-H 人类可读)；判断是否需要 gc。"
      }
    },
    {
      "name": "git check-ignore",
      "category": "g_maint",
      "description": "检查某路径为何被忽略，排查 .gitignore 规则。",
      "keywords": [
        "忽略检查",
        "check-ignore",
        ".gitignore",
        "调试"
      ],
      "examples": [
        {
          "cmd": "git check-ignore a.log",
          "desc": "看 a.log 是否被忽略"
        },
        {
          "cmd": "git check-ignore -v a.log",
          "desc": "显示命中的忽略规则"
        }
      ],
      "frequency": "中",
      "difficulty": "日常",
      "pitfalls": "-v 可定位是 .gitignore 的哪一行生效，调试忽略规则非常实用",
      "compare": null,
      "options": [
        {
          "flag": "<路径>...",
          "default": "无",
          "desc": "检查路径是否被忽略，命中则输出该路径。"
        },
        {
          "flag": "-v, --verbose",
          "default": "关闭",
          "desc": "同时显示匹配的忽略规则来源与行号，便于调试。"
        },
        {
          "flag": "-n, --non-matching",
          "default": "关闭",
          "desc": "也列出未被忽略的路径，便于核对。"
        },
        {
          "flag": "--no-index",
          "default": "关闭",
          "desc": "不依赖 .git 索引，对任意目录也能检查。"
        }
      ],
      "sample": {
        "output": "$ git check-ignore -v node_modules\n.gitignore:3:node_modules/  node_modules\n$ echo \"debug.log\" >> .gitignore; git check-ignore debug.log\ndebug.log",
        "explain": "`git check-ignore -v` 解释某文件为何被忽略(显示匹配的规则与所在 .gitignore 行)；排查\"该忽略却没忽略\"用。"
      }
    },
    {
      "name": "git archive",
      "category": "g_other",
      "description": "把某次提交导出为 tar/zip 快照，分发源码而不含 .git。",
      "keywords": [
        "导出",
        "git archive"
      ],
      "examples": [
        {
          "cmd": "git archive --format=zip HEAD > t.zip",
          "desc": "导出当前"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git archive --format=zip -o rel.zip v1.2.0\n$ unzip -l rel.zip | head\nArchive: rel.zip\n  src/main.py",
        "explain": "`git archive` 把某提交/标签导出为 tar/zip(不含 .git)；发版交付源码快照用，比 clone 干净。"
      }
    },
    {
      "name": "git check-attr",
      "category": "g_other",
      "description": "查询文件命中的 gitattributes 属性（如 text/eol/diff）。",
      "keywords": [
        "属性查询",
        "check-attr",
        "gitattributes"
      ],
      "examples": [
        {
          "cmd": "git check-attr text a.txt",
          "desc": "查 text 属性值"
        },
        {
          "cmd": "git check-attr -a a.txt",
          "desc": "查全部属性"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git check-attr text .gitattributes\n.gitattributes: text: auto\n$ git check-attr -a main.py\nmain.py: text: auto",
        "explain": "`git check-attr` 查询某文件应用的 .gitattributes 属性(text/eol/export-ignore 等)；确认换行/处理规则生效。"
      }
    },
    {
      "name": "git svn",
      "category": "g_other",
      "description": "与 Subversion 仓库双向同步，便于从 SVN 迁移到 Git。",
      "keywords": [
        "svn同步",
        "git svn",
        "迁移",
        "svn"
      ],
      "examples": [
        {
          "cmd": "git svn clone svn://host/repo",
          "desc": "克隆 SVN 仓库为 git"
        },
        {
          "cmd": "git svn fetch",
          "desc": "拉取 SVN 更新"
        },
        {
          "cmd": "git svn dcommit",
          "desc": "推送提交到 SVN"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": "用于从 SVN 迁移；dcommit 会把本地提交逐条转为 SVN 提交",
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git svn clone https://svn/repo\n(从 Subversion 仓库克隆为 Git)\n$ git svn rebase",
        "explain": "`git svn` 桥接 Subversion：把 SVN 仓库当 Git 操作；`rebase` 从 SVN 同步最新。迁移遗留 SVN 用。"
      }
    },
    {
      "name": "git ls-files",
      "category": "g_other",
      "description": "列出当前被跟踪的文件，配合模式过滤查看索引内容。",
      "keywords": [
        "列出文件",
        "git ls-files"
      ],
      "examples": [
        {
          "cmd": "git ls-files",
          "desc": "看已跟踪文件"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git ls-files\nREADME.md\nsrc/main.py\n$ git ls-files -m\nindex.html",
        "explain": "`git ls-files` 列出版本库跟踪的全部文件；`-m` 仅列已修改的，快速看当前改动范围。"
      }
    },
    {
      "name": "git rev-parse",
      "category": "g_other",
      "description": "把分支名/引用解析为底层 SHA-1，脚本中获取提交哈希。",
      "keywords": [
        "解析",
        "git rev-parse"
      ],
      "examples": [
        {
          "cmd": "git rev-parse HEAD",
          "desc": "得完整 SHA"
        },
        {
          "cmd": "git rev-parse --show-toplevel",
          "desc": "仓库根"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git rev-parse HEAD\n3a1b2c4f5e6d7...  (40 位完整 SHA)\n$ git rev-parse --abbrev-ref HEAD\nmain",
        "explain": "`git rev-parse` 解析引用为对象名(哈希)；`HEAD` 得完整 40 位 SHA，`--abbrev-ref HEAD` 得分支名。脚本取信息用。"
      }
    },
    {
      "name": "git rev-list",
      "category": "g_other",
      "description": "列出提交对象，--count 数提交数、可加范围做统计。",
      "keywords": [
        "列出提交",
        "git rev-list"
      ],
      "examples": [
        {
          "cmd": "git rev-list --count HEAD",
          "desc": "提交数"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git rev-list --count main\n142\n$ git rev-list --count main..feature\n3",
        "explain": "`git rev-list` 列出提交(沿逆向)；`--count` 统计提交数，main..feature 得 feature 领先 main 的提交数(3)。"
      }
    },
    {
      "name": "git cat-file",
      "category": "g_plumb",
      "description": "查看任意对象（blob/tree/commit）的内容与类型，探底仓库。",
      "keywords": [
        "对象查看",
        "git cat-file"
      ],
      "examples": [
        {
          "cmd": "git cat-file -p <sha>",
          "desc": "看对象内容"
        },
        {
          "cmd": "git cat-file -t <sha>",
          "desc": "看类型"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git cat-file -t 3a1b2c4\ncommit\n$ git cat-file -p HEAD\ntree 9c0d...\nauthor Alice ...\nfeat: add login",
        "explain": "`git cat-file` 查看任意对象的类型(-t)与内容(-p)；底层探查工具，确认对象结构与数据。"
      }
    },
    {
      "name": "git hash-object",
      "category": "g_plumb",
      "description": "计算并把内容写入对象库，返回其 SHA-1。",
      "keywords": [
        "哈希",
        "git hash-object"
      ],
      "examples": [
        {
          "cmd": "git hash-object f.txt",
          "desc": "得 SHA-1"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git hash-object -w hello.txt\n2d832d...  (生成并写入该文件的 blob SHA)\n$ git hash-object hello.txt\n2d832d...  (仅计算不写入)",
        "explain": "`git hash-object` 计算(或 `-w` 写入)文件的 blob 哈希(SHA-1)；理解 Git 如何以内容寻址存储文件。"
      }
    },
    {
      "name": "git update-index",
      "category": "g_plumb",
      "description": "直接操作索引（暂存区），底层控制哪些文件进提交。",
      "keywords": [
        "索引",
        "git update-index"
      ],
      "examples": [
        {
          "cmd": "git update-index --add f",
          "desc": "加入索引"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git update-index --add hello.txt\n(把文件加入索引/暂存区, 偏底层)\n$ git update-index --assume-unchanged big.bin",
        "explain": "`git update-index` 直接操作索引；`--add` 暂存文件，`--assume-unchanged` 让 Git 忽略某文件后续改动(加速大仓)。"
      }
    },
    {
      "name": "git write-tree",
      "category": "g_plumb",
      "description": "把当前索引写成一个树对象，返回其哈希。",
      "keywords": [
        "写树",
        "git write-tree"
      ],
      "examples": [
        {
          "cmd": "git write-tree",
          "desc": "生成树 SHA"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git write-tree\n9c0d1e2...  (根据当前索引生成 tree 对象 SHA)",
        "explain": "`git write-tree` 把暂存区当前状态序列化为一个 tree 对象并返回其 SHA；构建提交时由 commit-tree 引用。"
      }
    },
    {
      "name": "git commit-tree",
      "category": "g_plumb",
      "description": "用一个树对象创建提交对象，手动构造提交。",
      "keywords": [
        "创建提交",
        "git commit-tree"
      ],
      "examples": [
        {
          "cmd": "git commit-tree <tree> -p <parent> -m 'm'",
          "desc": "造提交"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git commit-tree 9c0d1e2 -p HEAD -m \"msg\"\n3a1b2c4...  (生成新 commit 对象)",
        "explain": "`git commit-tree` 用给定 tree、父提交与说明**直接创建提交对象**；底层命令，`git commit` 即在其上封装。"
      }
    },
    {
      "name": "git update-ref",
      "category": "g_plumb",
      "description": "底层更新引用（分支/标签）指向，脚本化维护指针。",
      "keywords": [
        "更新引用",
        "git update-ref"
      ],
      "examples": [
        {
          "cmd": "git update-ref refs/heads/x <sha>",
          "desc": "设分支指向"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git update-ref refs/heads/dev 3a1b2c4\n(把 dev 分支指针移动到某提交)",
        "explain": "`git update-ref` 直接改写引用(分支/标签)指向；等价于底层移动分支指针，脚本与高级操作使用。"
      }
    },
    {
      "name": "git show-ref",
      "category": "g_plumb",
      "description": "列出所有引用及其指向的提交，检查分支/标签映射。",
      "keywords": [
        "列出引用",
        "git show-ref"
      ],
      "examples": [
        {
          "cmd": "git show-ref",
          "desc": "看所有引用"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git show-ref\n3a1b2c4 refs/heads/main\n3a1b2c4 refs/remotes/origin/main",
        "explain": "`git show-ref` 列出所有本地与远程引用的 SHA；核对分支/标签指向，底层排查用。"
      }
    },
    {
      "name": "git symbolic-ref",
      "category": "g_plumb",
      "description": "读写符号引用（如 HEAD 指向哪个分支）。",
      "keywords": [
        "符号引用",
        "git symbolic-ref"
      ],
      "examples": [
        {
          "cmd": "git symbolic-ref HEAD refs/heads/main",
          "desc": "设 HEAD"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git symbolic-ref HEAD\nrefs/heads/main\n$ git symbolic-ref HEAD refs/heads/dev",
        "explain": "`git symbolic-ref` 读写符号引用(如 HEAD 指向哪个分支)；可改当前分支指向而不切工作区。"
      }
    },
    {
      "name": "git name-rev",
      "category": "g_plumb",
      "description": "把提交 SHA 映射为人类可读的引用名（如 main~2）。",
      "keywords": [
        "名称映射",
        "git name-rev"
      ],
      "examples": [
        {
          "cmd": "git name-rev <sha>",
          "desc": "得分支/标签名"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git name-rev 3a1b2c4\n3a1b2c4 main~2",
        "explain": "`git name-rev` 把提交哈希反解为可读引用名(如 main~2)；日志/报错里看到裸哈希时定位用。"
      }
    },
    {
      "name": "git for-each-ref",
      "category": "g_plumb",
      "description": "迭代所有引用并可自定义输出格式，批量统计。",
      "keywords": [
        "引用迭代",
        "git for-each-ref"
      ],
      "examples": [
        {
          "cmd": "git for-each-ref --format='%(refname)'",
          "desc": "列引用"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git for-each-ref --format='%(refname) %(objectname:short)' refs/tags\nrefs/tags/v1.2.0 3a1b2c4",
        "explain": "`git for-each-ref` 遍历引用并按格式输出(分支/标签/远程)；生成自定义列表，CI/脚本取数据用。"
      }
    },
    {
      "name": "git verify-pack",
      "category": "g_plumb",
      "description": "校验 pack 文件的完整性与索引，排查对象损坏。",
      "keywords": [
        "校验pack",
        "git verify-pack"
      ],
      "examples": [
        {
          "cmd": "git verify-pack -v f.pack",
          "desc": "详细校验"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git verify-pack -v .git/objects/pack/*.idx | head\n3a1b2c4... commit 1234 1 1",
        "explain": "`git verify-pack` 校验 pack 索引完整性并列出其中对象；`-v` 详列每个对象的类型/大小/偏移。"
      }
    },
    {
      "name": "git pack-objects",
      "category": "g_plumb",
      "description": "把对象打包成 pack 文件，传输与存储优化用。",
      "keywords": [
        "打包对象",
        "git pack-objects"
      ],
      "examples": [
        {
          "cmd": "git pack-objects out < objs",
          "desc": "生成 pack"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ echo HEAD | git pack-objects pack\n(把所列对象打包生成 pack-<SHA>.pack/.idx)",
        "explain": "`git pack-objects` 把对象列表打包成 pack 文件(传输/存储优化)；`git push` 内部即打包后发送。"
      }
    },
    {
      "name": "git index-pack",
      "category": "g_plumb",
      "description": "为收到的 pack 建立索引，clone/fetch 的底层步骤。",
      "keywords": [
        "pack索引",
        "git index-pack"
      ],
      "examples": [
        {
          "cmd": "git index-pack f.pack",
          "desc": "生成 idx"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git index-pack downloaded.pack\n(为收到的 pack 生成 .idx 索引)",
        "explain": "`git index-pack` 为 pack 文件建立索引(.idx)；接收端拿到 pack 后必须建索引才能使用，fetch 内部调用。"
      }
    },
    {
      "name": "git unpack-objects",
      "category": "g_plumb",
      "description": "把 pack 中的对象解包写入对象库。",
      "keywords": [
        "解包",
        "git unpack-objects"
      ],
      "examples": [
        {
          "cmd": "git unpack-objects < f.pack",
          "desc": "解包"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git unpack-objects < packfile\n(把 pack 流解包为松散对象)",
        "explain": "`git unpack-objects` 从 pack 流还原出单独对象文件；少量对象解包时用(大规模建议 index-pack)。"
      }
    },
    {
      "name": "git pack-refs",
      "category": "g_plumb",
      "description": "把松散引用打包成单个文件，减少目录项、加速读取。",
      "keywords": [
        "打包引用",
        "git pack-refs"
      ],
      "examples": [
        {
          "cmd": "git pack-refs --all",
          "desc": "压缩 refs"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git pack-refs --all\n(把 refs/heads 下松散引用打包进 packed-refs 文件)",
        "explain": "`git pack-refs --all` 将大量分支/标签引用合并为单个 packed-refs 文件，减少目录项、提升性能。"
      }
    },
    {
      "name": "git read-tree",
      "category": "g_plumb",
      "description": "把树对象读入索引，切换底层工作区状态。",
      "keywords": [
        "读树",
        "git read-tree"
      ],
      "examples": [
        {
          "cmd": "git read-tree <tree>",
          "desc": "载入索引"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git read-tree HEAD\n(把某 tree 读入索引/暂存区, 不碰工作区)",
        "explain": "`git read-tree` 把 tree 对象载入索引；底层操作，常用于 merge/checkout 的暂存区构建。"
      }
    },
    {
      "name": "git ls-tree",
      "category": "g_plumb",
      "description": "列出树对象的内容（路径、模式、哈希）。",
      "keywords": [
        "列树",
        "git ls-tree"
      ],
      "examples": [
        {
          "cmd": "git ls-tree HEAD",
          "desc": "看根树"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git ls-tree HEAD\n100644 blob 2d832d...  hello.txt\n040000 tree 9c0d1e2...  src",
        "explain": "`git ls-tree` 列出某 tree(提交/目录)下的条目及类型(100644 文件/040000 目录)与对象哈希；看目录结构用。"
      }
    },
    {
      "name": "git mktree",
      "category": "g_plumb",
      "description": "由 ls-tree 风格的输出构造树对象。",
      "keywords": [
        "建树",
        "git mktree"
      ],
      "examples": [
        {
          "cmd": "git ls-tree HEAD | git mktree",
          "desc": "重建树"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git mktree < entries.txt\n9c0d1e2...  (由条目清单生成 tree 对象 SHA)",
        "explain": "`git mktree` 从\"模式 类型 哈希 文件名\"条目清单构建 tree 对象；脚本化构造树结构用。"
      }
    },
    {
      "name": "git notes",
      "category": "g_plumb",
      "description": "给提交附加注记（不改动提交本身），补充背景说明。",
      "keywords": [
        "附注",
        "git notes"
      ],
      "examples": [
        {
          "cmd": "git notes add -m 'x' <sha>",
          "desc": "加注"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git notes add -m \"reviewed by Bob\" HEAD\n$ git notes show HEAD\nreviewed by Bob",
        "explain": "`git notes` 给提交附加**额外备注**(不改动提交本身)；审阅意见、补充背景可存此处，独立于历史。"
      }
    },
    {
      "name": "git replace",
      "category": "g_plumb",
      "description": "用另一个对象替换某次提交（而不改写历史），常用于对已达远程的提交做补丁式修正。",
      "keywords": [
        "替换对象",
        "git replace"
      ],
      "examples": [
        {
          "cmd": "git replace <sha> <sha2>",
          "desc": "临时替换"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git replace 3a1b2c4 7b8c9d0\n(用 7b8c9d0 替换 3a1b2c4 在历史中的出现, 便于调试不改原历史)",
        "explain": "`git replace` 建立替换引用：让某对象在遍历历史时显示为另一对象；调试旧提交而不改写原历史(注意推送需 --force-with-lease)。"
      }
    },
    {
      "name": "git filter-repo",
      "category": "g_adv",
      "description": "重写历史的推荐工具，可删除大文件、改路径、改身份。",
      "keywords": [
        "重写历史",
        "git filter-repo"
      ],
      "examples": [
        {
          "cmd": "git filter-repo --path dir/",
          "desc": "只保留某目录历史"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": "破坏性操作，先备份；取代已弃用 filter-branch",
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git filter-repo --path src/ --force\n(重写整个历史, 仅保留 src/ 目录, 移除其他)\n$ git filter-repo --replace-text secrets.txt",
        "explain": "`git filter-repo` 重写历史的现代工具(比 filter-branch 快且安全)；可清洗大文件/密钥、仅留子目录。会改所有提交哈希。"
      }
    },
    {
      "name": "git filter-branch",
      "category": "g_adv",
      "description": "重写历史的旧工具（已弃用），用 filter-repo 替代。",
      "keywords": [
        "重写历史",
        "git filter-branch"
      ],
      "examples": [
        {
          "cmd": "git filter-branch --tree-filter '...' HEAD",
          "desc": "改写"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": "已弃用，优先 filter-repo；慢且易错",
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git filter-branch --tree-filter 'rm -f secrets' HEAD\n(逐提交执行删除, 重写历史; 已不推荐)",
        "explain": "`git filter-branch` 旧式历史重写(删除某文件/改作者等)；功能强但慢且易错，**新项目优先用 filter-repo**。"
      }
    },
    {
      "name": "git subtree",
      "category": "g_adv",
      "description": "把子项目作为子树合并进仓库，比 submodule 更内聚。",
      "keywords": [
        "子树",
        "git subtree"
      ],
      "examples": [
        {
          "cmd": "git subtree add --prefix=lib url",
          "desc": "嵌入子项目"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git subtree add --prefix=vendor/lib https://.../lib main\n(把外部仓库作为子目录并入本仓库历史)\n$ git subtree pull --prefix=vendor/lib main",
        "explain": "`git subtree` 把另一仓库合并为子目录(区别于 submodule，无独立 .gitmodules)；`pull` 同步更新。单一仓库管理依赖用。"
      }
    },
    {
      "name": "git sparse-checkout",
      "category": "g_adv",
      "description": "只检出仓库的部分目录，巨型仓库提速显神威。",
      "keywords": [
        "稀疏检出",
        "git sparse-checkout"
      ],
      "examples": [
        {
          "cmd": "git sparse-checkout set src/",
          "desc": "只检某目录"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git sparse-checkout init --cone\n$ git sparse-checkout set src docs\n(只检出 src/ 与 docs/ 目录, 其余不落地)",
        "explain": "`git sparse-checkout` 只检出需要的目录(大仓提速)；`set src docs` 限定工作区仅含这两目录，减少文件数量。"
      }
    },
    {
      "name": "git rerere",
      "category": "g_adv",
      "description": "记录并复用冲突解决方案，反复合并时省去重复处理。",
      "keywords": [
        "重用解决",
        "git rerere"
      ],
      "examples": [
        {
          "cmd": "git config rerere.enabled true",
          "desc": "开启"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git config rerere.enabled true\n(启用\"重用记录的冲突解决方案\")\n(下次相同冲突自动复用上次解法)",
        "explain": "`git rerere`(reuse recorded resolution) 记录你解决过的冲突，重演时自动套用；频繁 rebase/merge 时省去重复解冲突。"
      }
    },
    {
      "name": "git instaweb",
      "category": "g_adv",
      "description": "启动一个本地 Web 界面浏览仓库，免命令行查看。",
      "keywords": [
        "web界面",
        "git instaweb"
      ],
      "examples": [
        {
          "cmd": "git instaweb",
          "desc": "本地起 gitweb"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git instaweb -d webrick\n(启动本地 Web 服务浏览仓库, 默认 http://127.0.0.1:1234)",
        "explain": "`git instaweb` 起一个本地 Web 界面浏览仓库(提交/差异)；临时查看仓库用，Ctrl+C 关闭。"
      }
    },
    {
      "name": "git credential",
      "category": "g_adv",
      "description": "管理凭证助手，安全缓存用户名/密码或令牌。",
      "keywords": [
        "凭证",
        "git credential"
      ],
      "examples": [
        {
          "cmd": "git config credential.helper store",
          "desc": "明文存密码"
        }
      ],
      "frequency": "低",
      "difficulty": "日常",
      "pitfalls": "store 明文存密码不安全，推荐 cache/osxkeychain",
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git credential fill\nprotocol=https\nhost=github.com\n(回显并缓存该主机的凭据, 免去重复输入密码)",
        "explain": "`git credential` 管理凭据助手(填充/存储/清除)；`fill` 按协议主机返回账号密码，配合缓存避免反复输入。"
      }
    },
    {
      "name": "git fast-export",
      "category": "g_adv",
      "description": "把仓库导出为通用流格式，迁移到别处或转换。",
      "keywords": [
        "导出流",
        "git fast-export"
      ],
      "examples": [
        {
          "cmd": "git fast-export --all",
          "desc": "导出供迁移"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git fast-export main > main.fe\n(把 main 分支导出为可读的流式格式)",
        "explain": "`git fast-export` 将提交历史导出为流格式(便于迁移/转换)；`git fast-import` 可再导入，跨系统搬家用。"
      }
    },
    {
      "name": "git fast-import",
      "category": "g_adv",
      "description": "从流格式快速导入，批量重建仓库历史。",
      "keywords": [
        "导入流",
        "git fast-import"
      ],
      "examples": [
        {
          "cmd": "git fast-import < stream",
          "desc": "导入"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git fast-import < main.fe\n(从流格式快速重建仓库历史)",
        "explain": "`git fast-import` 从 fast-export 生成的流**批量重建**提交/分支；大数据量迁移比逐条 commit 快得多。"
      }
    },
    {
      "name": "git daemon",
      "category": "g_transport",
      "description": "启动匿名 Git 服务，供他人通过 git:// 协议克隆/fetch。",
      "keywords": [
        "git服务",
        "git daemon"
      ],
      "examples": [
        {
          "cmd": "git daemon --base-path=/repos",
          "desc": "起只读服务"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git daemon --base-path=/srv/git --export-all\n(启动 Git 协议守护进程, 供 git:// 克隆访问)",
        "explain": "`git daemon` 提供 `git://` 只读协议服务；`--export-all` 导出目录下所有仓库，局域网共享用。"
      }
    },
    {
      "name": "git upload-pack",
      "category": "g_transport",
      "description": "服务端在拉取时上传对象，是 clone/fetch 的幕后进程。",
      "keywords": [
        "上传",
        "git upload-pack"
      ],
      "examples": [
        {
          "cmd": "git upload-pack repo",
          "desc": "被 fetch 调用"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git upload-pack /srv/git/repo\n(服务端进程, 响应 clone/fetch 发送对象; 通常由守护进程/SSH 调起)",
        "explain": "`git upload-pack` 服务端组件，处理客户端的 clone/fetch，打包并发送对象；通常经 git daemon 或 SSH 自动触发。"
      }
    },
    {
      "name": "git receive-pack",
      "category": "g_transport",
      "description": "服务端在推送时接收对象，是 push 的幕后进程。",
      "keywords": [
        "接收",
        "git receive-pack"
      ],
      "examples": [
        {
          "cmd": "git receive-pack repo",
          "desc": "被 push 调用"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git receive-pack /srv/git/repo\n(服务端进程, 接收 push 并写入对象/更新引用)",
        "explain": "`git receive-pack` 服务端组件，接收客户端的 push、写入对象并更新分支引用；push 时由远程自动调用。"
      }
    },
    {
      "name": "git http-backend",
      "category": "g_transport",
      "description": "作为 CGI 提供智能 HTTP 访问，让仓库可通过 Web 服务器服务。",
      "keywords": [
        "http后端",
        "git http-backend"
      ],
      "examples": [
        {
          "cmd": "git http-backend",
          "desc": "配合 web 服务器"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git http-backend\n(CGI 程序, 使普通 Web 服务器经 HTTP/HTTPS 提供 Git 服务)",
        "explain": "`git http-backend` 作为 CGI 运行，让 Apache/Nginx 通过 HTTP(S) 提供 Git 读写；无 SSH 环境下的标准部署方式。"
      }
    },
    {
      "name": "git send-pack",
      "category": "g_transport",
      "description": "向远程推送引用，push 的底层传输命令。",
      "keywords": [
        "推送",
        "git send-pack"
      ],
      "examples": [
        {
          "cmd": "git send-pack origin main",
          "desc": "底层 push"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git send-pack ssh://host/repo main\n(底层把本地引用/对象推送到远端, 被 git push 调用)",
        "explain": "`git send-pack` 是 `git push` 的底层实现，建立连接、协商并推送对象与引用；一般用 push 即可。"
      }
    },
    {
      "name": "git shell",
      "category": "g_transport",
      "description": "受限登录 shell，只允许执行 Git 相关命令，用于共享账号安全。",
      "keywords": [
        "受限shell",
        "git shell"
      ],
      "examples": [
        {
          "cmd": "git shell",
          "desc": "仅允许 git 操作"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git shell -c 'git-receive-pack \"/srv/git/repo\"'\n(受限登录 shell, 仅允许 Git 操作, 用作 SSH 账号的登录 shell)",
        "explain": "`git shell` 作为受限 shell 分配给仅做 Git 的账号；只能跑 Git 服务命令，无法获得普通 shell，提升安全。"
      }
    },
    {
      "name": "git upload-archive",
      "category": "g_transport",
      "description": "支持远程 git archive，让客户端能打包下载某快照。",
      "keywords": [
        "archive远程",
        "git upload-archive"
      ],
      "examples": [
        {
          "cmd": "git upload-archive repo",
          "desc": "配合 archive"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git upload-archive /srv/git/repo\n(响应 git archive --remote, 经协议打包远端仓库)",
        "explain": "`git upload-archive` 服务端组件，处理 `git archive --remote` 请求，把远端指定提交打包传回客户端。"
      }
    },
    {
      "name": "git cherry",
      "category": "g_branch",
      "description": "列出尚未合并到上游的提交（+）与已合并的（-），核对待合入。",
      "keywords": [
        "cherry",
        "未合并提交"
      ],
      "examples": [
        {
          "cmd": "git cherry",
          "desc": "对比当前分支与上游"
        },
        {
          "cmd": "git cherry origin/main",
          "desc": "指定上游比较"
        }
      ],
      "frequency": "中",
      "difficulty": "日常",
      "pitfalls": null,
      "compare": null,
      "options": [
        {
          "flag": "<上游> [<头>]",
          "default": "无",
          "desc": "对比上游与当前分支，+ 标记未合并提交、- 标记已合并提交。"
        },
        {
          "flag": "-v, --verbose",
          "default": "关闭",
          "desc": "同时显示每笔提交的主题说明。"
        }
      ],
      "sample": {
        "output": "$ git cherry main feature\n+ 9c0d1e2 fix: header\n- 3a1b2c4 feat: add login",
        "explain": "`git cherry` 比较两分支：`-` 表示已存在于上游、`+` 表示独有提交(尚未合并)；挑选要补的提交用。"
      }
    },
    {
      "name": "git show-branch",
      "category": "g_branch",
      "description": "以图形展示各分支的提交历史与分叉，对比分支走向。",
      "keywords": [
        "show-branch",
        "分支对比"
      ],
      "examples": [
        {
          "cmd": "git show-branch",
          "desc": "当前分支提交"
        },
        {
          "cmd": "git show-branch main dev",
          "desc": "对比两分支"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git show-branch\n! [dev] fix: x\n * [main] feat: y\n--",
        "explain": "`git show-branch` 以矩阵展示各分支的最近提交与分叉点；快速看清分支关系。"
      }
    },
    {
      "name": "git verify-commit",
      "category": "g_debug",
      "description": "验证某提交的 GPG 签名是否有效，确认来源可信。",
      "keywords": [
        "签名验证",
        "verify-commit"
      ],
      "examples": [
        {
          "cmd": "git verify-commit HEAD",
          "desc": "校验最新提交签名"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git verify-commit 3a1b2c4\nGood signature from \"Alice <alice@example.com>\"\n$ git verify-commit badhash\nNo signature found",
        "explain": "`git verify-commit` 校验某提交是否带**合法 GPG 签名**；输出 Good signature 或 No signature，验证提交来源可信。"
      }
    },
    {
      "name": "git verify-tag",
      "category": "g_debug",
      "description": "验证标签的 GPG 签名，确认发布版本未被篡改。",
      "keywords": [
        "标签签名",
        "verify-tag"
      ],
      "examples": [
        {
          "cmd": "git verify-tag v1.0.0",
          "desc": "校验标签签名"
        }
      ],
      "frequency": "低",
      "difficulty": "进阶",
      "pitfalls": null,
      "compare": null,
      "options": null,
      "sample": {
        "output": "$ git verify-tag v1.2.0\nGood signature from \"Alice <alice@example.com>\" ",
        "explain": "`git verify-tag` 校验标签的 GPG 签名；发布版本用标签签名后，用户可验真防篡改。"
      }
    }
  ]
};
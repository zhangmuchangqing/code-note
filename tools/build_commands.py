# -*- coding: utf-8 -*-
"""生成命令数据集 data/commands.json 与 data/commands.js

数据来源：
- Linux 命令：linux-commands-cheatsheet.pdf（Linuxize）提取的常用命令集，并补充分类扩展
- Git 命令：progit.pdf（Pro Git 官方手册）文档化的命令范围
命令均含中文说明、频率（高/中/低）、难度（入门/日常/进阶）、中文关键词、使用案例，
高频/易错命令额外含 pitfalls（易错警告）与 compare（命令对比）。
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
from command_options import OPTIONS  # noqa: E402
from command_intros import INTROS, PITFALLS, COMPARES  # noqa: E402
from command_outputs import OUTPUTS  # noqa: E402

ROOT = os.path.dirname(HERE)
DATA_DIR = os.path.join(ROOT, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# 分类：group 用于区分 Linux / Git 两大体系
CATEGORIES = [
    {"id": "g_config", "name": "仓库与配置", "group": "git"},
    {"id": "g_commit", "name": "暂存与提交", "group": "git"},
    {"id": "g_view", "name": "查看与比较", "group": "git"},
    {"id": "g_branch", "name": "分支与合并", "group": "git"},
    {"id": "g_remote", "name": "远程协作", "group": "git"},
    {"id": "g_undo", "name": "撤销与重置", "group": "git"},
    {"id": "g_patch", "name": "补丁与邮件", "group": "git"},
    {"id": "g_debug", "name": "调试", "group": "git"},
    {"id": "g_maint", "name": "维护", "group": "git"},
    {"id": "g_other", "name": "脚本与其他", "group": "git"},
    {"id": "g_plumb", "name": "底层命令 plumbing", "group": "git"},
    {"id": "g_adv", "name": "进阶工作流", "group": "git"},
    {"id": "g_transport", "name": "传输与服务", "group": "git"},
]


def c(name, cat, desc, kws, ex, freq, diff, pit=None, cmp=None):
    opts = OPTIONS.get(name)
    samp = OUTPUTS.get(name)
    return {
        "name": name,
        "category": cat,
        "description": INTROS.get(name, desc),
        "keywords": kws,
        "examples": [{"cmd": e[0], "desc": e[1]} for e in ex],
        "frequency": freq,
        "difficulty": diff,
        "pitfalls": pit if pit is not None else PITFALLS.get(name),
        "compare": cmp if cmp is not None else COMPARES.get(name),
        "options": [
            {"flag": o[0], "default": o[1], "desc": o[2]} for o in opts
        ] if opts else None,
        "sample": (
            {"output": samp[0], "explain": samp[1]} if samp else None
        ),
    }




GIT = [
    # ---- 仓库与配置 ----
    c("git init", "g_config", "初始化仓库", ["初始化", "仓库", "git init"],
      [("git init", "当前目录建仓库"), ("git init --bare", "建裸仓库（服务端）")], "高", "入门"),
    c("git clone", "g_config", "克隆仓库", ["克隆", "git clone"],
      [("git clone url", "克隆到同名目录"), ("git clone -b dev url", "克隆指定分支")], "高", "入门"),
    c("git config", "g_config", "配置", ["配置", "git config"],
      [("git config --global user.name 'x'", "设用户名"),
       ("git config --global user.email 'x@x.com'", "设邮箱"),
       ("git config --list", "查看当前生效配置"),
       ("git config --global alias.st status", "设别名（git st = git status）"),
       ("git config --global color.ui auto", "命令输出自动着色"),
       ("git config --global core.editor vi", "设默认编辑器")], "高", "入门"),
    c("git help", "g_config", "查看帮助", ["帮助", "git help"],
      [("git help commit", "看 commit 手册")], "中", "入门"),
    c("git var", "g_config", "显示 git 变量", ["变量", "git var"],
      [("git var GIT_AUTHOR_IDENT", "看作者身份")], "低", "进阶"),
    c("git version", "g_config", "显示版本", ["版本", "git version"],
      [("git version", "查看 git 版本")], "低", "入门"),
    c("git bugreport", "g_config", "生成缺陷报告", ["缺陷报告", "git bugreport"],
      [("git bugreport", "生成环境报告")], "低", "日常"),

    # ---- 暂存与提交 ----
    c("git status", "g_commit", "查看状态", ["状态", "git status"],
      [("git status", "看改动"), ("git status -s", "紧凑状态")], "高", "入门"),
    c("git add", "g_commit", "暂存改动", ["暂存", "git add"],
      [("git add .", "暂存全部"), ("git add -p", "交互暂存")], "高", "入门",
      "add . 会暂存所有，含敏感文件，注意 .gitignore"),
    c("git commit", "g_commit", "提交", ["提交", "git commit"],
      [("git commit -m 'msg'", "提交并附说明"),
       ("git commit -a -m 'msg'", "自动暂存已跟踪文件后提交"),
       ("git commit --amend", "修改上次提交（改说明或补内容）")], "高", "入门"),
    c("git rm", "g_commit", "删除并暂存", ["删除", "git rm"],
      [("git rm f.txt", "删文件并暂存删除"),
       ("git rm --cached f.txt", "停止跟踪但保留工作区文件")], "中", "入门"),
    c("git mv", "g_commit", "移动/重命名并暂存", ["移动", "git mv"],
      [("git mv a.txt b.txt", "重命名")], "中", "入门"),
    c("git clean", "g_commit", "删除未跟踪文件", ["清理", "git clean"],
      [("git clean -fd", "删未跟踪文件/目录"), ("git clean -n", "预览")], "中", "日常",
      "-fd 不可恢复，先 -n 预览"),
    c("git stage", "g_commit", "add 别名", ["暂存", "git stage"],
      [("git stage .", "同 add")], "低", "日常", None, "git stage 是 git add 的别名"),

    # ---- 查看与比较 ----
    c("git log", "g_view", "查看提交历史", ["历史", "git log"],
      [("git log", "默认历史"),
       ("git log --oneline --graph --all", "一行+拓扑图看全部分支"),
       ("git log --stat", "显示每次提交改动的文件与增删行"),
       ("git log --author='Name'", "按作者筛选提交"),
       ("git log --grep='关键词'", "在提交说明中搜索"),
       ("git log --follow <文件>", "追踪文件改名前的历史"),
       ("git log -5", "只显示最近 5 条")], "高", "入门"),
    c("git show", "g_view", "显示对象内容", ["显示", "git show"],
      [("git show", "看最近提交"),
       ("git show <sha>", "看某提交内容与差异"),
       ("git show <sha> --stat", "看改动文件与增删行")], "高", "日常"),
    c("git diff", "g_view", "查看差异", ["差异", "git diff"],
      [("git diff", "工作区 vs 暂存区"),
       ("git diff --staged", "暂存区 vs 上次提交"),
       ("git diff HEAD", "工作区 vs 上次提交（含暂存）"),
       ("git diff --cached", "--staged 的别名")], "高", "入门"),
    c("git blame", "g_view", "逐行标注作者", ["溯源", "git blame"],
      [("git blame f.txt", "看每行作者")], "中", "日常"),
    c("git grep", "g_view", "仓库内搜索", ["搜索", "git grep"],
      [("git grep 'func'", "在版本库搜")], "中", "日常"),
    c("git shortlog", "g_view", "按作者汇总提交", ["汇总", "git shortlog"],
      [("git shortlog -sn", "各作者提交数")], "低", "日常"),
    c("git describe", "g_view", "用标签描述提交", ["描述", "git describe"],
      [("git describe --tags", "最近标签+偏移")], "低", "日常"),
    c("git reflog", "g_view", "引用日志（含丢失提交）", ["引用日志", "git reflog"],
      [("git reflog", "看 HEAD 变动历史"),
       ("git reflog main", "看 main 分支的变动"),
       ("git reflog --all", "看所有引用的变动")], "中", "进阶",
      "误删提交可用 reflog 找回对应哈希后用 reset 恢复"),
    c("git whatchanged", "g_view", "显示提交改动文件", ["改动", "git whatchanged"],
      [("git whatchanged -p", "类 log 加补丁")], "低", "日常", None, "类似 git log 但侧重文件列表"),
    c("git difftool", "g_view", "用外部对比工具查看差异", ["外部对比", "difftool", "vimdiff", "meld"],
      [("git difftool", "用工具看工作区与暂存差异"), ("git difftool HEAD~1", "对比上一次提交")], "中", "日常",
      "需先配置 diff.tool（git config --global diff.tool vimdiff）；可视为图形化的 git diff"),

    # ---- 分支与合并 ----
    c("git branch", "g_branch", "分支管理", ["分支", "git branch"],
      [("git branch", "列本地分支（* 为当前）"),
       ("git branch feat", "从当前提交创建 feat 分支"),
       ("git branch -d feat", "删已合并分支"),
       ("git branch -D feat", "强制删未合并分支"),
       ("git branch --sort=-committerdate", "按最近提交排序列出")], "高", "入门"),
    c("git switch", "g_branch", "切换/新建分支", ["切换分支", "git switch"],
      [("git switch main", "切换"), ("git switch -c feat", "新建并切换")], "高", "日常", None,
      "switch 专用于分支（2.23+），比 checkout 清晰"),
    c("git checkout", "g_branch", "切换分支/恢复文件", ["检出", "撤销改动", "git checkout"],
      [("git checkout main", "切分支"),
       ("git checkout -- f.txt", "丢弃工作区改动"),
       ("git checkout <commit> -- f.txt", "从某历史版本恢复文件")], "高", "日常",
      "checkout 身兼切分支与恢复文件，易混淆；恢复文件建议用 restore，切分支用 switch"),
    c("git merge", "g_branch", "合并分支", ["合并", "git merge"],
      [("git merge feat", "合并 feat 到当前分支"),
       ("git merge --no-ff feat", "强制生成合并提交，保留拓扑"),
       ("git merge --squash feat", "压成单次提交再手动 commit")], "高", "日常"),
    c("git mergetool", "g_branch", "图形化解决冲突", ["解决冲突", "git mergetool"],
      [("git mergetool", "启动合并工具")], "中", "进阶"),
    c("git rebase", "g_branch", "变基", ["变基", "git rebase"],
      [("git rebase main", "把当前变基到 main"), ("git rebase -i HEAD~3", "交互整理")], "中", "进阶",
      "已推送的提交勿 rebase，会改写历史"),
    c("git cherry-pick", "g_branch", "复制某次提交", ["遴选", "git cherry-pick"],
      [("git cherry-pick <sha>", "复制到当前分支")], "中", "进阶"),
    c("git tag", "g_branch", "打标签", ["标签", "git tag"],
      [("git tag v1.0", "轻量标签指向当前提交"),
       ("git tag -a v1.0 -m 'rel'", "附注标签含说明"),
       ("git tag -l 'v*'", "列出匹配的标签"),
       ("git tag -d v0.1", "删除本地标签")], "中", "日常"),
    c("git range-diff", "g_branch", "比较两个提交区间", ["区间差异", "git range-diff"],
      [("git range-diff A..B C..D", "比较两区间")], "低", "进阶"),
    c("git merge-tree", "g_branch", "预览合并结果（不改动仓库）", ["预览合并", "merge-tree", "冲突检测"],
      [("git merge-tree --write-tree main feat", "计算合并树并报告冲突"), ("git merge-tree main feat", "纯文本合并输出")], "低", "进阶",
      "常用于 CI 检测能否无冲突合并；不修改工作区与提交历史"),

    # ---- 远程协作 ----
    c("git remote", "g_remote", "远程仓库管理", ["远程", "git remote"],
      [("git remote add origin url", "加远程"), ("git remote -v", "看远程")], "高", "入门"),
    c("git fetch", "g_remote", "拉取但不合并", ["拉取", "git fetch"],
      [("git fetch origin", "取远端全部更新"),
       ("git fetch origin main", "只取 main 分支"),
       ("git fetch -p", "同步删除过时远程分支")], "高", "日常"),
    c("git pull", "g_remote", "拉取并合并", ["拉取合并", "git pull"],
      [("git pull", "拉取并合并"), ("git pull --rebase", "变基式拉取")], "高", "日常",
      "pull 等价于 fetch+merge；用 --rebase 减少合并提交"),
    c("git push", "g_remote", "推送", ["推送", "git push"],
      [("git push -u origin main", "首次推送并关联上游"),
       ("git push --tags", "推送全部本地标签"),
       ("git push --force-with-lease", "安全强推（远程无他人新提交才覆盖）")], "高", "日常",
      "已推送的历史勿强推；必须时用 --force-with-lease，避免用 --force 覆盖他人提交；标签不会被自动推送，需 --tags"),
    c("git submodule", "g_remote", "子模块", ["子模块", "git submodule"],
      [("git submodule add url lib", "加子模块"), ("git submodule update --init", "初始化")], "低", "进阶"),
    c("git worktree", "g_remote", "多工作树", ["工作树", "git worktree"],
      [("git worktree add ../wt main", "另开一个分支目录")], "低", "进阶"),
    c("git bundle", "g_remote", "打包为单文件", ["打包", "git bundle"],
      [("git bundle create r.bundle --all", "离线传输用")], "低", "进阶"),
    c("git request-pull", "g_remote", "生成拉取请求说明", ["拉取请求", "git request-pull"],
      [("git request-pull base origin", "生成说明")], "低", "日常"),
    c("git ls-remote", "g_remote", "列出远程仓库的引用", ["列出远程", "ls-remote", "查看分支", "查看标签"],
      [("git ls-remote origin", "看远程分支与标签"), ("git ls-remote --heads origin", "仅看分支")], "中", "日常",
      "不拉取数据即可查看远端有哪些分支/标签，便于确认远程状态"),

    # ---- 撤销与重置 ----
    c("git reset", "g_undo", "重置", ["重置", "撤销提交", "git reset"],
      [("git reset --soft HEAD~1", "撤提交留改动"),
       ("git reset --mixed HEAD~1", "撤提交并取消暂存"),
       ("git reset -- <file>", "仅把某文件移出暂存区"),
       ("git reset --hard HEAD~1", "彻底丢弃工作区与暂存")], "高", "日常",
      "--hard 丢弃工作区改动，不可恢复；优先 --soft/--mixed；取消暂存单文件用 git reset -- <file>"),
    c("git restore", "g_undo", "恢复工作区/暂存", ["恢复", "撤销改动", "git restore"],
      [("git restore --staged f", "移出暂存"),
       ("git restore f", "丢弃工作区改动"),
       ("git restore f --source <commit>", "从某历史版本恢复文件")], "高", "日常", None,
      "restore 专用于恢复（2.23+），语义清晰"),
    c("git revert", "g_undo", "反向提交", ["撤销", "撤销提交", "git revert"],
      [("git revert <sha>", "生成抵消提交")], "中", "日常", None,
      "revert 不改历史，适合已推送；reset 改历史"),
    c("git stash", "g_undo", "暂存快照", ["暂存快照", "git stash"],
      [("git stash push -m 'wip'", "暂存当前改动"),
       ("git stash list", "列出所有暂存条目"),
       ("git stash pop", "恢复最近暂存并删除"),
       ("git stash drop", "删除最近一次暂存")], "中", "日常"),

    # ---- 补丁与邮件 ----
    c("git format-patch", "g_patch", "生成补丁邮件", ["生成补丁", "git format-patch"],
      [("git format-patch origin/main", "生成一系列 .patch")], "低", "进阶"),
    c("git am", "g_patch", "应用邮件补丁", ["应用补丁", "git am"],
      [("git am *.patch", "应用 mbox 补丁")], "低", "进阶"),
    c("git apply", "g_patch", "应用 diff 补丁", ["应用补丁", "git apply"],
      [("git apply p.patch", "应用补丁")], "低", "日常", None, "apply 不动提交；am 会创建提交"),
    c("git send-email", "g_patch", "发送补丁邮件", ["发送邮件", "git send-email"],
      [("git send-email *.patch", "发到邮件列表")], "低", "进阶"),
    c("git imap-send", "g_patch", "经 IMAP 发补丁", ["IMAP发送", "git imap-send"],
      [("git imap-send *.patch", "通过 IMAP 发送")], "低", "进阶"),
    c("git mailinfo", "g_patch", "提取邮件补丁信息", ["邮件信息", "git mailinfo"],
      [("git mailinfo msg patch < m", "解析邮件")], "低", "进阶"),

    # ---- 调试 ----
    c("git bisect", "g_debug", "二分定位引入问题的提交", ["二分查找", "git bisect"],
      [("git bisect start", "开始"), ("git bisect bad/good <sha>", "标记"), ("git bisect run ./test.sh", "自动")], "低", "进阶"),

    # ---- 维护 ----
    c("git gc", "g_maint", "垃圾回收", ["垃圾回收", "git gc"],
      [("git gc", "压缩对象")], "低", "日常"),
    c("git fsck", "g_maint", "检查对象库", ["检查", "git fsck"],
      [("git fsck", "校验完整性")], "低", "进阶"),
    c("git prune", "g_maint", "删除不可达对象", ["清理", "git prune"],
      [("git prune", "删悬空对象")], "低", "进阶"),
    c("git repack", "g_maint", "重新打包对象", ["重新打包", "git repack"],
      [("git repack -ad", "打包并删冗余")], "低", "进阶"),
    c("git maintenance", "g_maint", "后台维护", ["维护", "git maintenance"],
      [("git maintenance start", "开启定时维护")], "低", "日常"),
    c("git count-objects", "g_maint", "统计对象", ["统计", "git count-objects"],
      [("git count-objects -v", "详细统计")], "低", "日常"),
    c("git check-ignore", "g_maint", "检查文件为何被忽略", ["忽略检查", "check-ignore", ".gitignore", "调试"],
      [("git check-ignore a.log", "看 a.log 是否被忽略"), ("git check-ignore -v a.log", "显示命中的忽略规则")], "中", "日常",
      "-v 可定位是 .gitignore 的哪一行生效，调试忽略规则非常实用"),

    # ---- 脚本与其他 ----
    c("git archive", "g_other", "导出快照", ["导出", "git archive"],
      [("git archive --format=zip HEAD > t.zip", "导出当前")], "低", "日常"),
    c("git check-attr", "g_other", "查询文件的 gitattributes 属性", ["属性查询", "check-attr", "gitattributes"],
      [("git check-attr text a.txt", "查 text 属性值"), ("git check-attr -a a.txt", "查全部属性")], "低", "进阶"),
    c("git svn", "g_other", "与 Subversion 仓库双向同步", ["svn同步", "git svn", "迁移", "svn"],
      [("git svn clone svn://host/repo", "克隆 SVN 仓库为 git"), ("git svn fetch", "拉取 SVN 更新"), ("git svn dcommit", "推送提交到 SVN")], "低", "进阶",
      "用于从 SVN 迁移；dcommit 会把本地提交逐条转为 SVN 提交"),
    c("git ls-files", "g_other", "列出跟踪文件", ["列出文件", "git ls-files"],
      [("git ls-files", "看已跟踪文件")], "低", "日常"),
    c("git rev-parse", "g_other", "解析修订/路径", ["解析", "git rev-parse"],
      [("git rev-parse HEAD", "得完整 SHA"), ("git rev-parse --show-toplevel", "仓库根")], "低", "进阶"),
    c("git rev-list", "g_other", "列出提交对象", ["列出提交", "git rev-list"],
      [("git rev-list --count HEAD", "提交数")], "低", "进阶"),

    # ---- 底层命令 plumbing ----
    c("git cat-file", "g_plumb", "查看对象内容/类型", ["对象查看", "git cat-file"],
      [("git cat-file -p <sha>", "看对象内容"), ("git cat-file -t <sha>", "看类型")], "低", "进阶"),
    c("git hash-object", "g_plumb", "计算/写入对象哈希", ["哈希", "git hash-object"],
      [("git hash-object f.txt", "得 SHA-1")], "低", "进阶"),
    c("git update-index", "g_plumb", "操作索引", ["索引", "git update-index"],
      [("git update-index --add f", "加入索引")], "低", "进阶"),
    c("git write-tree", "g_plumb", "把索引写成树对象", ["写树", "git write-tree"],
      [("git write-tree", "生成树 SHA")], "低", "进阶"),
    c("git commit-tree", "g_plumb", "创建提交对象", ["创建提交", "git commit-tree"],
      [("git commit-tree <tree> -p <parent> -m 'm'", "造提交")], "低", "进阶"),
    c("git update-ref", "g_plumb", "更新引用", ["更新引用", "git update-ref"],
      [("git update-ref refs/heads/x <sha>", "设分支指向")], "低", "进阶"),
    c("git show-ref", "g_plumb", "列出引用", ["列出引用", "git show-ref"],
      [("git show-ref", "看所有引用")], "低", "进阶"),
    c("git symbolic-ref", "g_plumb", "读写符号引用", ["符号引用", "git symbolic-ref"],
      [("git symbolic-ref HEAD refs/heads/main", "设 HEAD")], "低", "进阶"),
    c("git name-rev", "g_plumb", "把 SHA 映射为引用名", ["名称映射", "git name-rev"],
      [("git name-rev <sha>", "得分支/标签名")], "低", "进阶"),
    c("git for-each-ref", "g_plumb", "迭代引用", ["引用迭代", "git for-each-ref"],
      [("git for-each-ref --format='%(refname)'", "列引用")], "低", "进阶"),
    c("git verify-pack", "g_plumb", "校验 pack 文件", ["校验pack", "git verify-pack"],
      [("git verify-pack -v f.pack", "详细校验")], "低", "进阶"),
    c("git pack-objects", "g_plumb", "打包对象", ["打包对象", "git pack-objects"],
      [("git pack-objects out < objs", "生成 pack")], "低", "进阶"),
    c("git index-pack", "g_plumb", "建 pack 索引", ["pack索引", "git index-pack"],
      [("git index-pack f.pack", "生成 idx")], "低", "进阶"),
    c("git unpack-objects", "g_plumb", "解包到对象库", ["解包", "git unpack-objects"],
      [("git unpack-objects < f.pack", "解包")], "低", "进阶"),
    c("git pack-refs", "g_plumb", "打包引用", ["打包引用", "git pack-refs"],
      [("git pack-refs --all", "压缩 refs")], "低", "进阶"),
    c("git read-tree", "g_plumb", "读树到索引", ["读树", "git read-tree"],
      [("git read-tree <tree>", "载入索引")], "低", "进阶"),
    c("git ls-tree", "g_plumb", "列树对象内容", ["列树", "git ls-tree"],
      [("git ls-tree HEAD", "看根树")], "低", "进阶"),
    c("git mktree", "g_plumb", "由 ls-tree 输出建树", ["建树", "git mktree"],
      [("git ls-tree HEAD | git mktree", "重建树")], "低", "进阶"),
    c("git notes", "g_plumb", "给提交加附注", ["附注", "git notes"],
      [("git notes add -m 'x' <sha>", "加注")], "低", "进阶"),
    c("git replace", "g_plumb", "替换对象", ["替换对象", "git replace"],
      [("git replace <sha> <sha2>", "临时替换")], "低", "进阶"),

    # ---- 进阶工作流 ----
    c("git filter-repo", "g_adv", "重写历史（推荐）", ["重写历史", "git filter-repo"],
      [("git filter-repo --path dir/", "只保留某目录历史")], "低", "进阶",
      "破坏性操作，先备份；取代已弃用 filter-branch"),
    c("git filter-branch", "g_adv", "重写历史（已弃用）", ["重写历史", "git filter-branch"],
      [("git filter-branch --tree-filter '...' HEAD", "改写")], "低", "进阶",
      "已弃用，优先 filter-repo；慢且易错"),
    c("git subtree", "g_adv", "子树合并", ["子树", "git subtree"],
      [("git subtree add --prefix=lib url", "嵌入子项目")], "低", "进阶"),
    c("git sparse-checkout", "g_adv", "稀疏检出", ["稀疏检出", "git sparse-checkout"],
      [("git sparse-checkout set src/", "只检某目录")], "低", "进阶"),
    c("git rerere", "g_adv", "重用冲突解决", ["重用解决", "git rerere"],
      [("git config rerere.enabled true", "开启")], "低", "进阶"),
    c("git instaweb", "g_adv", "启动 Web 界面", ["web界面", "git instaweb"],
      [("git instaweb", "本地起 gitweb")], "低", "日常"),
    c("git credential", "g_adv", "凭证管理", ["凭证", "git credential"],
      [("git config credential.helper store", "明文存密码")], "低", "日常",
      "store 明文存密码不安全，推荐 cache/osxkeychain"),
    c("git fast-export", "g_adv", "导出为流", ["导出流", "git fast-export"],
      [("git fast-export --all", "导出供迁移")], "低", "进阶"),
    c("git fast-import", "g_adv", "从流导入", ["导入流", "git fast-import"],
      [("git fast-import < stream", "导入")], "低", "进阶"),

    # ---- 传输与服务 ----
    c("git daemon", "g_transport", "匿名 Git 服务", ["git服务", "git daemon"],
      [("git daemon --base-path=/repos", "起只读服务")], "低", "进阶"),
    c("git upload-pack", "g_transport", "上传对象（拉取端）", ["上传", "git upload-pack"],
      [("git upload-pack repo", "被 fetch 调用")], "低", "进阶"),
    c("git receive-pack", "g_transport", "接收对象（推送端）", ["接收", "git receive-pack"],
      [("git receive-pack repo", "被 push 调用")], "低", "进阶"),
    c("git http-backend", "g_transport", "CGI 智能 HTTP", ["http后端", "git http-backend"],
      [("git http-backend", "配合 web 服务器")], "低", "进阶"),
    c("git send-pack", "g_transport", "推送引用", ["推送", "git send-pack"],
      [("git send-pack origin main", "底层 push")], "低", "进阶"),
    c("git shell", "g_transport", "受限登录 shell", ["受限shell", "git shell"],
      [("git shell", "仅允许 git 操作")], "低", "进阶"),
    c("git upload-archive", "g_transport", "支持 git archive 远程", ["archive远程", "git upload-archive"],
      [("git upload-archive repo", "配合 archive")], "低", "进阶"),

    # ===== 新增补充：Git =====
    c("git cherry", "g_branch", "列出尚未合并到上游的提交", ["cherry", "未合并提交"],
      [("git cherry", "对比当前分支与上游"), ("git cherry origin/main", "指定上游比较")], "中", "日常"),
    c("git show-branch", "g_branch", "展示分支提交历史/对比分支", ["show-branch", "分支对比"],
      [("git show-branch", "当前分支提交"), ("git show-branch main dev", "对比两分支")], "低", "进阶"),
    c("git verify-commit", "g_debug", "验证提交 GPG 签名", ["签名验证", "verify-commit"],
      [("git verify-commit HEAD", "校验最新提交签名")], "低", "进阶"),
    c("git verify-tag", "g_debug", "验证标签 GPG 签名", ["标签签名", "verify-tag"],
      [("git verify-tag v1.0.0", "校验标签签名")], "低", "进阶"),
]


def main():
    cmds = []
    for _name in ("LINUX", "GIT"):
        _lst = globals().get(_name)
        if _lst:
            cmds += _lst
    data = {"categories": CATEGORIES, "commands": cmds}
    json_path = os.path.join(DATA_DIR, "commands.json")
    js_path = os.path.join(DATA_DIR, "commands.js")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("window.COMMAND_DATA = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";")
    linux_n = sum(1 for x in data["commands"] if x["category"] in {c["id"] for c in CATEGORIES if c["group"] == "linux"})
    git_n = sum(1 for x in data["commands"] if x["category"] in {c["id"] for c in CATEGORIES if c["group"] == "git"})
    print("OK ->", json_path)
    print("Linux 命令数:", linux_n)
    print("Git   命令数:", git_n)
    print("合计:", len(data["commands"]))


if __name__ == "__main__":
    main()

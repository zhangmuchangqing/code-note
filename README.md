# code-note

本仓库由以下原仓库合并而成，项目内容未做任何修改，各子目录保留原仓库的完整提交历史。

## 项目目录

1. llmops
2. Redis----note
3. Fast-ApI--note
4. python-learning-test
5. mysql-note
6. Docker-learnnote
7. linux-cheatsheet
8. git-cheatsheet
9. opencv-License-Plate-Recognition
10. FAST-API-AI
11. html-1
12. llmops-ui

---

## llmops

# llmos API接口文档

---

## Redis----note

无

---

## Fast-ApI--note

无

---

## python-learning-test



python编程学习日记

---

## mysql-note

无

---

## Docker-learnnote

无

---

## linux-cheatsheet

# Linux 命令速查指南

> 🌐 **在线使用**：[https://jiangbei0921.github.io/linux-cheatsheet/](https://jiangbei0921.github.io/linux-cheatsheet/)（打开即可直接搜索，无需安装）

纯前端、零依赖、全中文的命令行查询与学习工具。面向 AI 时代的初学者：不只是"查命令"，更帮你**读懂、练会，并在模拟面试中真正用熟** AI 生成的命令。

## 功能特性

- **536 条命令**：Linux 536 条（含 Vim 编辑器 133 条），覆盖文件操作、进程管理、网络、权限、磁盘、压缩、包管理、环境变量、容器与 Docker 等 18 个分类；每条含中文说明、常用参数示例、典型场景、易错警告与命令对比。
- **中文关键词搜索**：输入"删除文件""修改权限""查看日志"等自然语言片段即可匹配对应命令，同时支持命令名检索。
- **分类导航**：文件操作、进程管理、网络、Vim 编辑器、权限、磁盘、压缩、包管理、环境变量、容器与 Docker 等 18 个分类，按功能分组浏览。
- **频率 × 难度双标注**：用 `高/中/低` × `入门/日常/进阶` 帮你区分优先级，初学者先看高频入门。
- **一键复制**：每条命令与示例均可一键复制，界面全中文，离线可用。
- **执行示例与输出解释**：每条命令均附真实终端输出样例与逐行解读，直观展示参数作用、输出含义与使用场景，帮你"读懂"而不仅是"会用"。
- **顶部五大模块**：`命令速查`（原功能）／`熟练度检测`／`模拟面试`／`指令查询`／`指令生成`，顶部 Tab 一键切换。
- **指令熟练度检测（纯前端，A+B 双模式）**：在「自测清单」中逐条自评（已掌握 / 模糊 / 不会）实时生成掌握度地图与分类进度、薄弱点；或在「实战任务」中面对中文场景亲手写命令，按关键令牌即时校验并给出正确率与薄弱点。无需联网或 Key。
- **AI 模拟面试（需自带 Key）**：大模型扮演面试官实时追问，结束生成评价报告；内置市面几乎所有主流大模型——OpenAI、Anthropic(Claude)、Google Gemini、OpenRouter(聚合网关)、DeepSeek、通义千问、智谱 GLM、Kimi(Moonshot)、Groq、Mistral、Together 等，均可浏览器直连，Key 仅存浏览器本地、只发往对应服务商。
- **指令查询（纯前端，离线）**：粘贴或输入一条完整命令（如 `chmod 755 app.sh`、`find . -name "*.log" -delete`、`tar -xzf a.tar.gz`），自动拆解命令名与各参数/选项的作用，并展示使用案例、易错警告与命令对比。
- **任务 → 指令生成（纯前端，离线）**：用一句话描述你想完成的任务（如"删除当前目录所有 .log 文件""找出占用空间最大的前 10 个目录"），从全库匹配最相关指令并给出可直接执行的示例与「查看含义」跳转。
- **GitHub 仓库链接**：右上角 GitHub 图标，点击直达仓库（Star / Fork 实时计数已不再展示，减少外部依赖与隐私顾虑）。

## 使用方式

- **在线（推荐）**：直接访问 👉 [https://jiangbei0921.github.io/linux-cheatsheet/](https://jiangbei0921.github.io/linux-cheatsheet/)，打开即可在浏览器中搜索、浏览、复制所有命令，无需任何安装或配置。
- **本地**：直接双击 `index.html`，即可在浏览器中离线使用（数据通过 `data/commands.js` 注入，无需服务器）。
- **源码仓库**：[https://github.com/jiangbei0921/linux-cheatsheet](https://github.com/jiangbei0921/linux-cheatsheet)
- **五大模块入口**：顶部 Tab 切换「命令速查 / 熟练度检测 / 模拟面试 / 指令查询 / 指令生成」。其中「指令查询」与「指令生成」为纯本地离线模块，输入命令或任务即可获得解析与推荐；「熟练度检测」与「模拟面试」按 Linux 分组。

## 更新日志

> 每次改动的简洁记录（完整技术细节见 `docs/技术文档.md`）。在线地址：[https://jiangbei0921.github.io/linux-cheatsheet/](https://jiangbei0921.github.io/linux-cheatsheet/)（GitHub Pages，基于 `main` 分支自动部署，打开即可搜索）。

- **2026-08-16** 新增「容器与 Docker」分类（536 条 / 18 类）：新增 `docker`、`docker run`、`docker ps`、`docker images`、`docker pull`、`docker push`、`docker build`、`docker exec`、`docker logs`、`docker stop`、`docker start`、`docker restart`、`docker rm`、`docker rmi`、`docker compose`、`docker volume`、`docker network`、`docker system` 共 18 条，含中文介绍/选项/输出样例。
- **2026-08-06** 对照 6 份 Linux 速查 PDF 补充常用命令（518 条 / 17 类）：新增 `bc`、`unlink`、`dirs`、`resize2fs`、`pvcreate`、`lvcreate`、`lpr`、`lpq`、`lprm` 共 9 条，并补全中文介绍/选项/输出样例。
- **2026-08-06** 新增「环境变量」分类（509 条 / 17 类）：新增 `declare`、`typeset`，并将原散落在「编辑器与工具」「Shell 内建命令」的 `env`、`printenv`、`export` 收拢至该分类，统一环境变量相关指令入口。
- **2026-08-04** 项目拆分为 linux-cheatsheet 与 git-cheatsheet 两个独立仓库；本仓库专注 Linux 命令（507 条 / 16 类），Git 命令已拆分至 git-cheatsheet。
- **2026-08-02** 全量新增「执行示例与输出解释」：507 条命令均附真实终端输出与逐行解读，详情页一键读懂参数与输出含义。
- **2026-08-02** 修复失效服务商配置导致的崩溃，为 AI 面试加 90s 超时保护并修正高亮正则转义。
- **2026-08-02** 新增「指令生成」模块：按任务描述匹配最相关指令。
- **2026-08-02** 新增「指令查询」模块：拆解命令名与各参数含义。
- **2026-08-02** 移除顶栏 Star/Fork 实时计数与首页 Hero 标签，仅保留 GitHub 仓库跳转链接。
- **2026-08-02** 全网补充常用命令，指令库由 483 扩至 507 条（含 Vim 133 条）。
- **2026-08-02** 熟练度检测重构为 A+B：自测清单逐条自评 + 实战任务手写命令即时校验。
- **2026-08-02** AI 模拟面试接入 OpenAI、Claude、Gemini 等 11 家主流大模型，支持浏览器直连。
- **2026-08-02** 顶部新增「熟练度检测」「AI 模拟面试」两大模块，命令速查功能完整保留。
- **2026-08-02** 头部重构为单条紧凑工具栏：Logo 缩小、搜索前置、适配窄屏、调整吸顶偏移。

## 目录结构

| 文件 | 说明 |
|------|------|
| `index.html` / `styles.css` / `app.js` | 前端页面与交互逻辑 |
| `data/commands.json` | 命令数据源（规范格式） |
| `data/commands.js` | `window.COMMAND_DATA`，供 `file://` 直接加载 |
| `tools/build_commands.py` | 命令数据生成脚本（单一事实来源） |
| `docs/技术文档.md` | 完整技术文档 |

## 许可

本项目采用 **[MIT 许可证](LICENSE)**，可自由使用、修改、分发（含商业用途），只需保留原始版权声明与许可声明。

© 2026 jiangbei0921 — 命令说明为原创中文解读。

---

## git-cheatsheet

# Git 命令速查指南

> 🌐 **在线使用**：[https://jiangbei0921.github.io/git-cheatsheet/](https://jiangbei0921.github.io/git-cheatsheet/)（打开即可直接搜索，无需安装）

纯前端、零依赖、全中文的命令行查询与学习工具。面向 AI 时代的初学者：不只是"查命令"，更帮你**读懂、练会，并在模拟面试中真正用熟** AI 生成的命令。

## 功能特性

- **107 条命令**：Git 107 条，覆盖仓库配置、暂存提交、分支合并、远程协作、撤销重置、补丁调试等 13 个分类；每条含中文说明、常用参数示例、典型场景、易错警告与命令对比。
- **中文关键词搜索**：输入"撤销提交""查看日志""暂存文件"等自然语言片段即可匹配对应命令，同时支持命令名检索。
- **分类导航**：仓库与配置、暂存与提交、查看与比较、分支与合并、远程协作、撤销与重置、补丁与邮件、调试、维护、脚本与其他、底层命令、进阶工作流、传输与服务等 13 个分类，按 Git 工作流分组浏览。
- **频率 × 难度双标注**：用 `高/中/低` × `入门/日常/进阶` 帮你区分优先级，初学者先看高频入门。
- **一键复制**：每条命令与示例均可一键复制，界面全中文，离线可用。
- **执行示例与输出解释**：每条命令均附真实终端输出样例与逐行解读，直观展示参数作用、输出含义与使用场景，帮你"读懂"而不仅是"会用"。
- **顶部五大模块**：`命令速查`（原功能）／`熟练度检测`／`模拟面试`／`指令查询`／`指令生成`，顶部 Tab 一键切换。
- **指令熟练度检测（纯前端，A+B 双模式）**：选 Git，在「自测清单」中逐条自评（已掌握 / 模糊 / 不会）实时生成掌握度地图与分类进度、薄弱点；或在「实战任务」中面对中文场景亲手写命令，按关键令牌即时校验并给出正确率与薄弱点。无需联网或 Key。
- **AI 模拟面试（需自带 Key）**：选 Git，大模型扮演面试官实时追问，结束生成评价报告；内置市面几乎所有主流大模型——OpenAI、Anthropic(Claude)、Google Gemini、OpenRouter(聚合网关)、DeepSeek、通义千问、智谱 GLM、Kimi(Moonshot)、Groq、Mistral、Together 等，均可浏览器直连，Key 仅存浏览器本地、只发往对应服务商。
- **指令查询（纯前端，离线）**：粘贴或输入一条完整命令（如 `git commit -m "feat: x"`、`git rebase -i HEAD~3`、`git log --oneline -p`），自动拆解命令名与各参数/选项的作用，并展示使用案例、易错警告与命令对比。
- **任务 → 指令生成（纯前端，离线）**：用一句话描述你想完成的任务（如"把本地修改提交并推送到远程""撤销最近一次提交但保留工作区改动"），从全库匹配最相关指令并给出可直接执行的示例与「查看含义」跳转。
- **GitHub 仓库链接**：右上角 GitHub 图标，点击直达仓库（Star / Fork 实时计数已不再展示，减少外部依赖与隐私顾虑）。

## 使用方式

- **在线（推荐）**：直接访问 👉 [https://jiangbei0921.github.io/git-cheatsheet/](https://jiangbei0921.github.io/git-cheatsheet/)，打开即可在浏览器中搜索、浏览、复制所有命令，无需任何安装或配置。
- **本地**：直接双击 `index.html`，即可在浏览器中离线使用（数据通过 `data/commands.js` 注入，无需服务器）。
- **源码仓库**：[https://github.com/jiangbei0921/git-cheatsheet](https://github.com/jiangbei0921/git-cheatsheet)
- **五大模块入口**：顶部 Tab 切换「命令速查 / 熟练度检测 / 模拟面试 / 指令查询 / 指令生成」。其中「指令查询」与「指令生成」为纯本地离线模块，输入命令或任务即可获得解析与推荐；「熟练度检测」与「模拟面试」按 Git 分组。

## 更新日志

> 每次改动的简洁记录（完整技术细节见 `docs/技术文档.md`）。在线地址：[https://jiangbei0921.github.io/git-cheatsheet/](https://jiangbei0921.github.io/git-cheatsheet/)（GitHub Pages，基于 `main` 分支自动部署，打开即可搜索）。

- **2026-08-06** 依据 5 份 Git 速查表同步更新：补充 feature 分支约定、合并策略（--squash/--no-ff/--ff-only）、提交信息格式，以及 16 条命令的示例与缺失选项（branch/create/-D/--sort、commit -a、push --tags、log --stat/--author/--grep/--follow、diff HEAD/--cached、reset -- <file>、stash list/drop、restore --source 等）。保持 107 条 / 13 类。
- **2026-08-04** 项目拆分为 linux-cheatsheet 与 git-cheatsheet 两个独立仓库；本仓库专注 Git 命令（107 条 / 13 类），Linux 命令已拆分至 linux-cheatsheet。
- **2026-08-02** 全量新增「执行示例与输出解释」：107 条命令均附真实终端输出与逐行解读，详情页一键读懂参数与输出含义。
- **2026-08-02** 修复失效服务商配置导致的崩溃，为 AI 面试加 90s 超时保护并修正高亮正则转义。
- **2026-08-02** 新增「指令生成」模块：按任务描述匹配最相关指令。
- **2026-08-02** 新增「指令查询」模块：拆解命令名与各参数含义。
- **2026-08-02** 移除顶栏 Star/Fork 实时计数与首页 Hero 标签，仅保留 GitHub 仓库跳转链接。
- **2026-08-02** 全网补充常用命令，指令库由 483 扩至 107 条（Git）。
- **2026-08-02** 熟练度检测重构为 A+B：自测清单逐条自评 + 实战任务手写命令即时校验。
- **2026-08-02** AI 模拟面试接入 OpenAI、Claude、Gemini 等 11 家主流大模型，支持浏览器直连。
- **2026-08-02** 顶部新增「熟练度检测」「AI 模拟面试」两大模块，命令速查功能完整保留。
- **2026-08-02** 头部重构为单条紧凑工具栏：Logo 缩小、搜索前置、适配窄屏、调整吸顶偏移。

## 目录结构

| 文件 | 说明 |
|------|------|
| `index.html` / `styles.css` / `app.js` | 前端页面与交互逻辑 |
| `data/commands.json` | 命令数据源（规范格式） |
| `data/commands.js` | `window.COMMAND_DATA`，供 `file://` 直接加载 |
| `tools/build_commands.py` | 命令数据生成脚本（单一事实来源） |
| `docs/技术文档.md` | 完整技术文档 |

## 许可

本项目采用 **[MIT 许可证](LICENSE)**，可自由使用、修改、分发（含商业用途），只需保留原始版权声明与许可声明。

© 2026 jiangbei0921 — 命令说明为原创中文解读。

---

## opencv-License-Plate-Recognition

# -opencv-
基于opencv算法识别红绿灯

---

## FAST-API-AI

无

---

## html-1

无

---

## llmops-ui

# llmops-ui

This template should help get you started developing with Vue 3 in Vite.

## Recommended IDE Setup

[VS Code](https://code.visualstudio.com/) + [Vue (Official)](https://marketplace.visualstudio.com/items?itemName=Vue.volar) (and disable Vetur).

## Recommended Browser Setup

- Chromium-based browsers (Chrome, Edge, Brave, etc.):
  - [Vue.js devtools](https://chromewebstore.google.com/detail/vuejs-devtools/nhdogjmejiglipccpnnnanhbledajbpd)
  - [Turn on Custom Object Formatter in Chrome DevTools](http://bit.ly/object-formatters)
- Firefox:
  - [Vue.js devtools](https://addons.mozilla.org/en-US/firefox/addon/vue-js-devtools/)
  - [Turn on Custom Object Formatter in Firefox DevTools](https://fxdx.dev/firefox-devtools-custom-object-formatters/)

## Type Support for `.vue` Imports in TS

TypeScript cannot handle type information for `.vue` imports by default, so we replace the `tsc` CLI with `vue-tsc` for type checking. In editors, we need [Volar](https://marketplace.visualstudio.com/items?itemName=Vue.volar) to make the TypeScript language service aware of `.vue` types.

## Customize configuration

See [Vite Configuration Reference](https://vite.dev/config/).

## Project Setup

```sh
yarn
```

### Compile and Hot-Reload for Development

```sh
yarn dev
```

### Type-Check, Compile and Minify for Production

```sh
yarn build
```

### Run Unit Tests with [Vitest](https://vitest.dev/)

```sh
yarn test:unit
```

### Lint with [ESLint](https://eslint.org/)

```sh
yarn lint
```

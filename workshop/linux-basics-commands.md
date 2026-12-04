---
layout: article
title: Linux 基础知识与常用命令
permalink: /workshop/linux-basics-commands/
section: workshop
description: 面向初学者的 Ubuntu 终端、路径、文件、权限、进程与网络命令入门
---

# Linux 基础知识与常用命令（自学入门）

> 阅读对象：第一次使用 Ubuntu 终端的工作室同学<br>
> 学习目标：看懂路径和命令格式，能管理自己的文件、查看程序状态、读懂常见报错<br>
> 练习范围：只在自己的主目录 `~` 下操作

这篇资料配合[Ubuntu 与 OpenCV 开发基础概念](/workshop/ubuntu-opencv-concepts/)和[Ubuntu 与 OpenCV 开发环境一周任务书](/tasks/ubuntu-opencv-week1/)阅读。先在终端中完成本文的小练习，再去安装开发工具或编译项目。命令不需要一次背完；遇到问题时，知道该查哪一类命令更重要。

## 1. Linux、Ubuntu 和终端分别是什么

**Linux** 是操作系统内核，负责管理硬件、内存、进程等资源。**Ubuntu** 将 Linux 内核、系统工具、软件仓库和桌面组合起来，是一种 Linux 发行版。**终端**是输入文字命令并查看结果的窗口；Ubuntu 桌面和终端可以同时使用，它们访问的是同一套文件和程序。

终端中负责理解命令的程序叫 **Shell**。Ubuntu 中常见的是 Bash。它读入你输入的文字，找到对应程序，把参数交给程序，再显示输出和错误信息。

例如在终端输入：

```bash
pwd
```

`pwd` 会显示当前所在目录。下面的例子若以 `$` 开头，`$` 只表示“这里是终端提示符”，**不要把 `$` 一起输入**。

常用操作：按 `Tab` 补全文件名，按上方向键找回上一条命令，按 `Ctrl+C` 停止正在前台运行的命令，按 `Ctrl+L` 清屏。关掉终端窗口不等于删掉磁盘上的文件。

## 2. 先弄清路径，再输入命令

Linux 的文件从根目录 `/` 开始组织。你的个人文件通常在 `/home/用户名/`，缩写为 `~`。例如 `~/projects/demo` 表示主目录下的 `projects/demo`。

| 写法 | 含义 | 例子 |
| --- | --- | --- |
| `/` | 整个目录树的起点 | `/home` |
| `~` | 当前用户的主目录 | `~/Documents` |
| `.` | 当前目录 | `./hello` 表示运行当前目录中的程序 |
| `..` | 上一级目录 | `cd ..` |
| 绝对路径 | 从 `/` 开始，不依赖当前目录 | `/home/student/note.txt` |
| 相对路径 | 从当前目录开始 | `notes/today.txt` |

文件名区分大小写：`Data.txt` 和 `data.txt` 是两个名字。文件名含空格时用引号包住，例如 `cat "实验记录 01.txt"`。输入路径时先用 `pwd` 确认自己在哪，再用 `ls` 查看有什么。

一条命令通常写成“**命令名 选项 参数**”：

```bash
ls -l ~/Documents
```

这里 `ls` 是命令名，`-l` 是让它显示详细信息的选项，`~/Documents` 是目标目录。不同命令的选项并不通用；不确定时先看 `命令 --help` 或 `man 命令`，在 `man` 页面按 `q` 退出。

## 3. 建立一个安全练习目录

打开终端，逐行输入下面的命令。每行执行后先看结果，再输入下一行。

```bash
mkdir -p ~/linux-practice
cd ~/linux-practice
pwd
printf 'hello Linux\n' > note.txt
ls -l
cat note.txt
```

- `mkdir -p` 建立目录；目录已存在时不会报错。
- `cd` 切换当前目录；`pwd` 用来核对位置。
- `printf` 输出文字；`>` 把输出写入 `note.txt`。如果文件原本有内容，`>` 会**覆盖**它。
- `ls -l` 查看文件清单；`cat` 查看短文本文件内容。

后面的示例默认你仍在 `~/linux-practice`。如果离开了，先执行 `cd ~/linux-practice`。

## 4. 文件与目录：最常用的一组命令

| 命令 | 用途 | 在练习目录中的例子 |
| --- | --- | --- |
| `pwd` | 显示当前位置 | `pwd` |
| `ls` | 列出目录内容 | `ls -lah`；`-a` 包含隐藏文件，`-h` 让大小易读 |
| `cd` | 切换目录 | `cd ~/linux-practice`；`cd ..` 返回上一级 |
| `mkdir` | 新建目录 | `mkdir -p notes/2026` |
| `touch` | 新建空文件；已有文件会更新时间 | `touch todo.txt` |
| `cp` | 复制文件 | `cp note.txt note-copy.txt` |
| `mv` | 移动或改名 | `mv note-copy.txt note-backup.txt` |
| `rm` | 删除文件，不进入回收站 | `rm -i todo.txt`；`-i` 会先询问 |
| `file` | 粗略判断文件类型 | `file note.txt` |

先练复制和改名：

```bash
cp note.txt note-copy.txt
mv note-copy.txt note-backup.txt
ls -l
```

`cp` 和 `mv` 的最后一个参数是目标。目标文件若已存在，内容可能被覆盖；操作前先 `ls -l` 核对。`rm` 删除通常不能像图形界面那样从回收站恢复。初学阶段只在自己的练习目录中使用 `rm -i`，不要复制不理解的批量删除命令。

## 5. 查看和搜索内容

| 命令 | 适合什么情况 | 例子 |
| --- | --- | --- |
| `cat` | 一次显示短文件 | `cat note.txt` |
| `less` | 分页阅读长文件；按 `q` 退出 | `less note.txt` |
| `head` | 看文件开头 | `head -n 5 note.txt` |
| `tail` | 看文件末尾 | `tail -n 5 note.txt` |
| `grep` | 在文本中找包含某词的行 | `grep -n 'Linux' note.txt` |
| `find` | 按文件名找文件 | `find . -name '*.txt'` |
| `wc` | 统计行数、词数和字节数 | `wc -l note.txt` |

`grep -n` 前面的数字是行号。`find .` 中的 `.` 表示从当前目录开始找。`*.txt` 用单引号包住，是让 `find` 自己按模式查找。`tail -f 文件名` 可持续观察程序写入的日志；看完按 `Ctrl+C` 退出。

例如：

```bash
grep -n 'Linux' note.txt
find . -name '*.txt'
wc -l note.txt
```

如果 `grep` 没找到内容，它可能不显示任何文字；这不一定表示命令坏了。先用 `ls` 检查文件名，再用 `cat` 检查文件内容。

## 6. 输入、输出、重定向与管道

程序通常有标准输入、标准输出和标准错误三条通道。初学时先记住三个符号：

| 符号 | 作用 | 例子 |
| --- | --- | --- |
| `>` | 将输出写到文件，覆盖原内容 | `printf 'first\n' > log.txt` |
| `>>` | 将输出追加到文件末尾 | `printf 'second\n' >> log.txt` |
| `\|` | 把左侧命令的输出交给右侧命令 | `ls -1 \| grep txt` |

下面两行执行后，`log.txt` 应有两行：

```bash
printf 'first\n' > log.txt
printf 'second\n' >> log.txt
cat log.txt
```

不要把 `>` 用在尚未备份的重要文件上。命令显示在终端的内容不一定都来自标准输出；错误信息通常走标准错误，所以有些报错不会被简单的 `>` 写进文件。

## 7. 用户、权限和 `sudo`

每个文件都有拥有者和访问权限。运行 `ls -l note.txt` 可能看到类似 `-rw-r--r--` 的开头：第一位表示文件类型，后面三组分别是拥有者、同组用户和其他用户的读 `r`、写 `w`、执行 `x` 权限。目录上的 `x` 关系到能否进入目录，不等同于“运行这个目录”。

常用命令：

```bash
whoami
ls -l note.txt
command -v python3
```

`whoami` 显示当前用户名；`command -v` 告诉你某个命令从哪里找到。自己编写的脚本若确实需要作为程序运行，可先确认内容，再用 `chmod +x 脚本名` 给它增加执行权限。

`sudo` 表示以管理员身份执行后面的命令，可能要求输入当前用户密码。**输入密码时终端通常不显示字符或星号，这是正常的。**只有在明确知道目标和影响时才使用 `sudo`；普通的 `cd`、`ls`、写自己主目录中的文件都不需要它。看到 `Permission denied` 时，先检查路径和权限，不要立即在原命令前加 `sudo`。

## 8. 软件、进程、磁盘和网络

### 8.1 查软件是否可用

```bash
python3 --version
g++ --version
command -v git
apt show git
```

前两行查看版本；`command -v git` 查看命令位置；`apt show git` 查看 Ubuntu 软件仓库中的软件包信息。若某个命令显示 `command not found`，先核对拼写，再确认软件是否已安装。Ubuntu 的 `apt update` 是更新软件包索引，`apt install 包名` 才是安装软件包；安装通常需要 `sudo`，并应先确认包名与来源。

### 8.2 看程序是否还在运行

```bash
ps -ef | grep python
top
```

`ps` 显示进程，`grep` 过滤相关行；筛选结果也可能包含 `grep python` 自己。`top` 实时显示进程和资源使用情况，按 `q` 退出。前台程序卡住时可先按 `Ctrl+C`；`kill 进程号` 只用于你确认属于自己且确实需要结束的进程。

### 8.3 看磁盘空间和网络地址

```bash
df -h
du -sh ~/linux-practice
ip addr
ping -c 4 127.0.0.1
```

`df -h` 看各文件系统剩余空间，`du -sh` 看某个目录占用空间。`ip addr` 显示网卡地址；`127.0.0.1` 是本机回环地址，能 ping 通它**不能证明互联网已连通**。需要连接树莓派时，先按[树莓派连接说明](/raspberry-pi/)核对设备和地址，再在网络可达的前提下使用 `ssh 用户名@主机地址`。不要把密码写进命令或上传到 Git 仓库。

## 9. 从源代码到可运行程序

下面的例子把一段 C++ 代码保存为文件，再用编译器生成程序：

```bash
cd ~/linux-practice
printf '#include <iostream>\nint main() { std::cout << "Hello, Linux!\\n"; }\n' > hello.cpp
g++ hello.cpp -o hello
./hello
```

`hello.cpp` 是源文件；`g++` 是 C++ 编译器；`-o hello` 指定输出程序名；`./hello` 表示运行当前目录里的程序。只输入 `hello` 时，Shell 通常不会自动在当前目录找它。若提示 `g++: command not found`，说明编译器可能未安装，应回到开发环境任务书检查安装步骤。

## 10. 遇到报错时按什么顺序查

| 看到的现象 | 先检查什么 |
| --- | --- |
| `command not found` | 命令是否拼错；`command -v 命令名` 能否找到 |
| `No such file or directory` | `pwd`、`ls`、路径大小写和空格引号 |
| `Permission denied` | 是否在操作别人的文件；`ls -l` 查看权限 |
| 程序运行后无输出 | 程序是否还在等待输入；用 `Ctrl+C` 返回提示符 |
| 磁盘写入失败 | `df -h` 查看剩余空间；检查目标目录权限 |
| SSH 连接失败 | 本机与目标是否同网段、目标 IP 是否正确、目标是否开机 |

排查时尽量保留**输入的命令、完整报错、`pwd` 和相关文件的 `ls -l` 结果**。这四项往往比“它不行了”更能帮助同学和教师定位问题。求助时不要附上密码、令牌或私钥。

## 11. 自查：能否独立完成

在不看答案的情况下，尝试回答并现场操作：

1. `~`、`.`、`..` 分别指哪里？`pwd` 和 `ls` 的结果有什么区别？
2. 在 `~/linux-practice` 中复制、改名并查看一个文件，说明 `cp` 与 `mv` 的区别。
3. 从 `note.txt` 找到包含 `Linux` 的行，并显示行号。
4. 解释 `>` 与 `>>` 的区别；为什么操作重要文件前应先确认目标路径？
5. 运行 `g++ hello.cpp -o hello` 后，哪个是源文件，哪个是生成的程序？
6. 遇到 `Permission denied` 时，为什么不应立刻加 `sudo`？

能够完成这些操作，就具备了继续学习 Git、OpenCV、SSH 和单片机开发环境所需的基本终端能力。新的命令继续用 `--help`、`man` 和自己的练习目录验证，不必靠死记硬背。

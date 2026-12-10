# OxShell

\<p align="center">   \<img src="[https://capsule-render.vercel.app/api?type=rect&height=260&color=0:050505,30:111827,65:172554,100:050505&text=OxShell&fontSize=100&fontColor=FFFFFF&fontAlignY=43&desc=MADE%20BY%20OMNEX%20%20%7C%20%20MADE%20IN%20PYTHON&descSize=17&descColor=9CA3AF&descAlignY=68&animation=fadeIn](https://capsule-render.vercel.app/api?type=rect\&height=260\&color=0:050505,30:111827,65:172554,100:050505\&text=OxShell\&fontSize=100\&fontColor=FFFFFF\&fontAlignY=43\&desc=MADE%20BY%20OMNEX%20%20%7C%20%20MADE%20IN%20PYTHON\&descSize=17\&descColor=9CA3AF\&descAlignY=68\&animation=fadeIn)" width="100%"> \</p>

\<p align="center">   \<b>A custom shell written in Python.\</b>   \<br>   Variables, calculations, conditions and filesystem commands in one terminal. \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/PYTHON-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/PYTHON-3.10%2B-3776AB?style=for-the-badge\&logo=python\&logoColor=white)">   \<img src="[https://img.shields.io/badge/BUILT_BY-OMNEX-171717?style=for-the-badge](https://img.shields.io/badge/BUILT_BY-OMNEX-171717?style=for-the-badge)">   \<img src="[https://img.shields.io/badge/PLATFORM-4_OS-2563EB?style=for-the-badge](https://img.shields.io/badge/PLATFORM-4_OS-2563EB?style=for-the-badge)"> \</p>

\<p align="center">   \<img src="[https://capsule-render.vercel.app/api?type=rect&height=2&color=0:050505,50:3B82F6,100:050505](https://capsule-render.vercel.app/api?type=rect\&height=2\&color=0:050505,50:3B82F6,100:050505)" width="100%"> \</p>

## 01 / Overview

OxShell is a lightweight command-line environment built with Python.

It has its own command handling, variable storage, arithmetic operations, basic comparisons, loops and filesystem utilities.

The goal is simple: a compact shell that runs directly from a Python file.

## 02 / Features

\<table>   \<tr>     \<td width="50%">       \<h3>01. Variables\</h3>       Store, access and delete values.     \</td>     \<td width="50%">       \<h3>02. Arithmetic\</h3>       Perform calculations without spaces.     \</td>   \</tr>   \<tr>     \<td>       \<h3>03. Conditions\</h3>       Compare values with operators.     \</td>     \<td>       \<h3>04. Loops\</h3>       Run basic range iterations.     \</td>   \</tr>   \<tr>     \<td>       \<h3>05. Filesystem\</h3>       Create, read, copy and remove files.     \</td>     \<td>       \<h3>06. Navigation\</h3>       Browse and change directories.     \</td>   \</tr> \</table>

## 03 / Installation

Choose your operating system.

### \<img src="[https://cdn.simpleicons.org/linux/FCC624](https://cdn.simpleicons.org/linux/FCC624)" width="21" height="21" align="center"> Linux

```bash
# Debian / Ubuntu
sudo apt update
sudo apt install python3 git

# Get OxShell
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell

# Launch
python3 main.py
```

**Arch Linux**

```bash
sudo pacman -S python git
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python main.py
```

### \<img src="[https://commons.wikimedia.org/wiki/Special\:FilePath/Termux.svg](https://commons.wikimedia.org/wiki/Special\:FilePath/Termux.svg)" width="22" height="22" align="center"> Termux / Android

```bash
pkg update && pkg upgrade
pkg install python git

git clone https://github.com/oxcodexx/OxShell.git
cd OxShell

python main.py
```

### \<img src="[https://cdn.simpleicons.org/windows11/0078D4](https://cdn.simpleicons.org/windows11/0078D4)" width="22" height="22" align="center"> Windows

Install Python 3 and Git, then open PowerShell or Git Bash.

```powershell
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell

python main.py
```

If Python is available through the Windows launcher:

```powershell
py main.py
```

### \<img src="[https://cdn.simpleicons.org/apple/FFFFFF](https://cdn.simpleicons.org/apple/FFFFFF)" width="22" height="22" align="center"> macOS

Install Python 3 and Git. With Homebrew:

```bash
brew install python git
```

Clone and run:

```bash
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell

python3 main.py
```

---

## 04 / Command Reference

| Command  | Function                  |
| :------- | :------------------------ |
| `echo`   | Display text or variables |
| `x = 10` | Store a variable          |
| `len`    | Get string length         |
| `type`   | Identify variable type    |
| `del`    | Delete a variable         |
| `input`  | Receive user input        |
| `if`     | Compare values            |
| `for`    | Iterate over a range      |
| `ls`     | List directory contents   |
| `pwd`    | Show current directory    |
| `cd`     | Change directory          |
| `mkdir`  | Create a directory        |
| `touch`  | Create a file             |
| `rm`     | Remove a file             |
| `cat`    | Read a file               |
| `cp`     | Copy a file               |
| `whoami` | Display current username  |
| `clear`  | Clear the terminal        |
| `q`      | Exit OxShell              |

## 05 / Examples

**Variable handling**

```bash
name = OmneX
echo name
```

**Arithmetic**

```bash
2+2
10*5
100/4
2**8
20//3
```

**Comparisons**

```bash
if 10>5
if 20==20
if 15!=10
```

**Iteration**

```bash
for i in range(5)
```

**User input**

```bash
input name Enter your name:
echo name
```

**File operations**

```bash
pwd
ls
mkdir projects
cd projects
touch hello.txt
```

## 06 / Project Structure

```text
OxShell/
│
├── main.py
└── README.md
```

## 07 / Requirements

- Python 3.10 or newer
- Git
- Any supported terminal

No third-party Python packages are required.

---

\<p align="center">
&#x20; \<img src="[https://capsule-render.vercel.app/api?type=rect&height=150&color=0:050505,45:172554,100:050505&section=footer&text=OX%20%E2%80%A2%20SHELL&fontSize=45&fontColor=FFFFFF&fontAlignY=43&desc=OMNEX%20%2F%20PYTHON&descSize=15&descColor=93C5FD&descAlignY=72](https://capsule-render.vercel.app/api?type=rect\&height=150\&color=0:050505,45:172554,100:050505\&section=footer\&text=OX%20%E2%80%A2%20SHELL\&fontSize=45\&fontColor=FFFFFF\&fontAlignY=43\&desc=OMNEX%20%2F%20PYTHON\&descSize=15\&descColor=93C5FD\&descAlignY=72)" width="100%">
&#x20; \<br>\<br>
&#x20; \<b>DEVELOPED BY OMNEX\</b>
&#x20; \<br>
&#x20; \<sub>OX-CODEX · Python\</sub>
&#x20; \<br>\<br>
&#x20; \<a href="[https://github.com/oxcodexx](https://github.com/oxcodexx)">GITHUB PROFILE\</a>
\</p>


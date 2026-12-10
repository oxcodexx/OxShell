# 🜲 OxShell

\<p align="center">
&#x20; \<img src="[https://capsule-render.vercel.app/api?type=rounded&height=240&color=0:030712,25:111827,50:1e293b,75:172554,100:020617&text=OxShell&fontSize=100&fontColor=FFFFFF&fontAlignY=43&desc=MADE%20BY%20OMNEX%20%E2%80%A2%20POWERED%20BY%20PYTHON&descSize=16&descColor=93C5FD&descAlignY=70&animation=fadeIn](https://capsule-render.vercel.app/api?type=rounded\&height=240\&color=0:030712,25:111827,50:1e293b,75:172554,100:020617\&text=OxShell\&fontSize=100\&fontColor=FFFFFF\&fontAlignY=43\&desc=MADE%20BY%20OMNEX%20%E2%80%A2%20POWERED%20BY%20PYTHON\&descSize=16\&descColor=93C5FD\&descAlignY=70\&animation=fadeIn)" width="100%">
\</p>

\<p align="center">   \<b>A custom command-line shell, built with Python.\</b>   \<br>   A compact terminal environment with its own commands, variables, calculations and filesystem operations. \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/BUILT_BY-OMNEX-111827?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/BUILT_BY-OMNEX-111827?style=for-the-badge\&logo=github\&logoColor=white)">   \<img src="[https://img.shields.io/badge/POWERED_BY-PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/POWERED_BY-PYTHON-3776AB?style=for-the-badge\&logo=python\&logoColor=white)">   \<img src="[https://img.shields.io/badge/VERSION-1.0-334155?style=for-the-badge](https://img.shields.io/badge/VERSION-1.0-334155?style=for-the-badge)"> \</p>

---

## ◈ About OxShell

OxShell is a lightweight command-line shell developed in Python. It brings a collection of terminal-style operations together in a single interactive environment.

It handles user commands through its own command-processing logic, allowing users to work with variables, perform calculations, compare values, run basic iterations and manage files and directories.

The goal is to keep the shell simple to run while exploring the fundamentals behind command-line environments.

## ◈ Core Features

| Component            | Description                                     |
| :------------------- | :---------------------------------------------- |
| Variable Storage     | Create, access and delete stored values.        |
| Arithmetic Engine    | Perform basic mathematical operations.          |
| Comparisons          | Evaluate conditions using comparison operators. |
| Range Iteration      | Execute basic `range()` loops.                  |
| User Input           | Accept input directly through the shell.        |
| Text Output          | Display messages and stored variables.          |
| Filesystem           | Create, read, copy and remove files.            |
| Directory Navigation | Browse and switch between directories.          |
| System Information   | Display the current username and directory.     |

---

## ◈ Installation

OxShell runs on systems that support Python. Choose your platform below.

### 🐧 Linux

\<p align="center">
&#x20; \<img src="[https://cdn.simpleicons.org/linux/FCC624](https://cdn.simpleicons.org/linux/FCC624)" width="72" alt="Linux">
\</p>

**Ubuntu / Debian**

```bash
sudo apt update
sudo apt install python3 git
```

**Arch Linux**

```bash
sudo pacman -S python git
```

**Clone and launch**

```bash
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python3 main.py
```

### 📱 Termux / Android

\<p align="center">
&#x20; \<img src="[https://upload.wikimedia.org/wikipedia/commons/b/b5/Termux.svg](https://upload.wikimedia.org/wikipedia/commons/b/b5/Termux.svg)" width="76" alt="Termux">
\</p>

Install the required packages:

```bash
pkg update && pkg upgrade
pkg install python git
```

Clone the repository and start OxShell:

```bash
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python main.py
```

### 🪟 Windows

\<p align="center">   \<img src="[https://cdn.simpleicons.org/windows11/0078D4](https://cdn.simpleicons.org/windows11/0078D4)" width="76" alt="Windows 11"> \</p>

Install Python 3 and Git for Windows. Make sure Python is added to PATH during installation.

Open PowerShell or Git Bash:

```powershell
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python main.py
```

If `python` is not recognized, try:

```powershell
py main.py
```

### 🍎 macOS

\<p align="center">   \<img src="[https://cdn.simpleicons.org/apple/FFFFFF](https://cdn.simpleicons.org/apple/FFFFFF)" width="72" alt="Apple"> \</p>

Install Python and Git using Homebrew:

```bash
brew install python git
```

Clone and launch:

```bash
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python3 main.py
```

---

## ◈ Command Reference

| Command  | Description                              |
| :------- | :--------------------------------------- |
| `echo`   | Display text or a stored variable.       |
| `x = 10` | Create or update a variable.             |
| `len`    | Return the length of text or a variable. |
| `type`   | Identify a stored variable's data type.  |
| `del`    | Delete a stored variable.                |
| `input`  | Read input from the user.                |
| `if`     | Compare two values.                      |
| `for`    | Iterate over a numeric range.            |
| `ls`     | List files and directories.              |
| `pwd`    | Display the current directory.           |
| `cd`     | Change the working directory.            |
| `mkdir`  | Create a directory.                      |
| `touch`  | Create a new file.                       |
| `rm`     | Remove a file.                           |
| `cat`    | Read and display a file.                 |
| `cp`     | Copy a file.                             |
| `whoami` | Display the current username.            |
| `clear`  | Clear the terminal screen.               |
| `q`      | Exit OxShell.                            |

## ◈ Usage Examples

**01 — Variables**

```text
name = OmneX
echo name
```

**02 — Arithmetic**

```text
2 + 2
10 * 5
100 / 4
2 ** 8
20 // 3
```

**03 — Comparisons**

```text
if 10 > 5
if 20 == 20
if 15 != 10
```

**04 — Loops**

```text
for i in range(5)
```

**05 — User Input**

```text
input name Enter your name:
echo name
```

**06 — Filesystem Operations**

```text
pwd
ls
mkdir projects
cd projects
touch hello.txt
```

---

## ◈ Project Structure

```text
OxShell/
│
├── main.py
└── README.md
```

The shell implementation is contained in `main.py`. This README covers installation, available commands and usage examples.

## ◈ Requirements

- Python 3.10 or newer
- Git
- A terminal or command-line application

**Dependencies:** No third-party Python packages are required.

## ◈ Project Details

| Detail     | Information |
| :--------- | :---------- |
| Project    | OxShell     |
| Version    | 1.0         |
| Language   | Python      |
| Developer  | OmneX       |
| Repository | OX-CODEX    |

\<p align="center">
&#x20; \<img src="[https://capsule-render.vercel.app/api?type=rounded&height=155&color=0:020617,35:172554,65:1e293b,100:020617&section=footer&text=OX%20%E2%80%A2%20SHELL&fontSize=48&fontColor=FFFFFF&fontAlignY=42&desc=ENGINEERED%20IN%20PYTHON%20%2F%20OMNEX&descSize=14&descColor=93C5FD&descAlignY=72&animation=fadeIn](https://capsule-render.vercel.app/api?type=rounded\&height=155\&color=0:020617,35:172554,65:1e293b,100:020617\&section=footer\&text=OX%20%E2%80%A2%20SHELL\&fontSize=48\&fontColor=FFFFFF\&fontAlignY=42\&desc=ENGINEERED%20IN%20PYTHON%20%2F%20OMNEX\&descSize=14\&descColor=93C5FD\&descAlignY=72\&animation=fadeIn)" width="100%">
&#x20; \<br>
&#x20; \<b>DEVELOPED BY OMNEX\</b>
&#x20; \<br>
&#x20; \<sub>OX-CODEX · Python Project\</sub>
&#x20; \<br>\<br>
&#x20; \<a href="[https://github.com/oxcodexx](https://github.com/oxcodexx)">GitHub Profile\</a>
\</p>


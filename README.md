# 🜲 OxShell

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:09090b,50:171717,100:292524&height=220&section=header&text=OxShell&fontSize=85&fontColor=ffffff&fontAlignY=45&desc=MADE%20BY%20OMNEX%20%E2%80%A2%20MADE%20IN%20PYTHON&descSize=15&descAlignY=72&animation=fadeIn" width="100%">
</p>

<p align="center">
  <b>A small shell. Built from scratch.</b>
  <br>
  A Python-powered command-line environment for everyday terminal-style operations.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/MADE%20BY-OMNEX-black?style=for-the-badge">
  <img src="https://img.shields.io/badge/MADE%20IN-PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/VERSION-1.0-222222?style=for-the-badge">
</p>

---

## ◈ About

**OxShell** is a mini command-line shell written in Python.

It comes with variable handling, arithmetic operations, basic conditions, loops and filesystem commands — all inside one simple terminal interface.

No complicated setup. Just Python and a terminal.

## ◈ Features

| Feature | Description |
|:--|:--|
| Variables | Store and access values |
| Arithmetic | Basic mathematical operations |
| Conditions | Compare values |
| Loops | Basic range iteration |
| Input | Accept user input |
| Echo | Display text and variables |
| Filesystem | Create, read, copy and remove files |
| Navigation | Move between directories |
| User | Display current username |

---

## ◈ Installation

Choose your platform and get started.

### 🐧 Linux

<p align="center">
  <img src="https://cdn.simpleicons.org/linux/FCC624" width="85">
</p>

```bash
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python3 main.py
```

If Python is not installed:

**Ubuntu / Debian**
```bash
sudo apt update
sudo apt install python3 git
```

**Arch Linux**
```bash
sudo pacman -S python git
```

### 📱 Termux

<p align="center">
  <img src="https://cdn.simpleicons.org/termux/000000" width="85">
</p>

Open Termux and run:

```bash
pkg update && pkg upgrade
pkg install python git
```

Clone and launch:

```bash
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python main.py
```

### 🪟 Windows

<p align="center">
  <img src="https://cdn.simpleicons.org/windows/0078D4" width="85">
</p>

Install Python and Git, then open PowerShell or Git Bash:

```powershell
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python main.py
```

If `python` doesn't work, try:

```powershell
py main.py
```

### 🍎 macOS

<p align="center">
  <img src="https://cdn.simpleicons.org/apple/FFFFFF" width="85">
</p>

Install Git and Python 3 if needed:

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

## ◈ Commands

| Command | Description |
|:--|:--|
| `echo` | Print text or variables |
| `x = 10` | Create a variable |
| `len` | Get text length |
| `type` | Check variable type |
| `del` | Delete a variable |
| `input` | Receive user input |
| `if` | Compare values |
| `for` | Iterate over a range |
| `ls` | List files |
| `pwd` | Show current directory |
| `cd` | Change directory |
| `mkdir` | Create a folder |
| `touch` | Create a file |
| `rm` | Remove a file |
| `cat` | Read a file |
| `cp` | Copy a file |
| `whoami` | Show current user |
| `clear` | Clear the terminal |
| `q` | Exit OxShell |

## ◈ Quick Look

**Variables**
```bash
name = OmneX
echo name
```

**Mathematics**
```bash
2+2
10*5
100/4
2**8
20//3
```

**Conditions**
```bash
if 10>5
if 20==20
```

**Loops**
```bash
for i in range(5)
```

**Input**
```bash
input name Enter your name:
echo name
```

**Filesystem**
```bash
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

## ◈ Requirements

- Python 3.10+
- Git
- A terminal

No external Python packages required.

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:292524,50:171717,100:09090b&height=140&section=footer&text=MADE%20BY%20OMNEX&fontSize=30&fontColor=ffffff&animation=fadeIn" width="100%">
  <br>
  <b>MADE IN PYTHON 🐍</b>
  <br>
  <sub>Built with curiosity. Developed by OmneX.</sub>
  <br><br>
  <a href="https://github.com/oxcodexx">GitHub · OX-CODEX</a>
</p>

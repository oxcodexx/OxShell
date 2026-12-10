# 🜲 OxShell

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rounded&color=0:020617,20:111827,45:334155,70:1e293b,100:09090b&height=240&section=header&text=OxShell&fontSize=100&fontColor=ffffff&fontAlignY=43&desc=MADE%20BY%20OMNEX%20%E2%80%A2%20MADE%20IN%20PYTHON&descSize=15&descColor=94A3B8&descAlignY=72&animation=fadeIn" width="100%">
</p>

<p align="center">
  <b>A small shell. Built from scratch.</b>
  <br>
  A Python-powered command-line environment for everyday terminal-style operations.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/MADE%20BY-OMNEX-111827?style=for-the-badge&logo=github&logoColor=white">
  <img src="https://img.shields.io/badge/MADE%20IN-PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/VERSION-1.0-334155?style=for-the-badge">
  <img src="https://img.shields.io/badge/DEPENDENCIES-NONE-166534?style=for-the-badge">
</p>

<p align="center">
  <a href="https://github.com/oxcodexx/OxShell">Repository</a>
  &nbsp; ◆ &nbsp;
  <a href="#installation">Installation</a>
  &nbsp; ◆ &nbsp;
  <a href="#commands">Commands</a>
</p>

---

## ◈ About

**OxShell** is a mini command-line shell written in Python.

It comes with variable handling, arithmetic operations, basic conditions, loops and filesystem commands — all inside one simple terminal interface.

No complicated setup. Just Python and a terminal.

## ◈ Features

<table>
  <tr>
    <td width="50%">
      <h3>⌘ Variables</h3>
      Store and access values.
    </td>
    <td width="50%">
      <h3>∑ Arithmetic</h3>
      Perform mathematical operations.
    </td>
  </tr>
  <tr>
    <td>
      <h3>⑂ Conditions</h3>
      Compare values using operators.
    </td>
    <td>
      <h3>↻ Loops</h3>
      Perform basic range iteration.
    </td>
  </tr>
  <tr>
    <td>
      <h3>⌨ User Input</h3>
      Accept input directly in the shell.
    </td>
    <td>
      <h3>▤ Filesystem</h3>
      Create, read, copy and remove files.
    </td>
  </tr>
  <tr>
    <td>
      <h3>▣ Navigation</h3>
      Move between directories.
    </td>
    <td>
      <h3>◉ User Information</h3>
      Display the current username.
    </td>
  </tr>
</table>

---

## ◈ Installation

Choose your platform and get started.

### 🐧 Linux

<p align="center">
  <img src="https://cdn.simpleicons.org/linux/FCC624" width="76" alt="Linux">
</p>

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

### 📱 Termux

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/b/b5/Termux.svg" width="76" alt="Termux">
</p>

Open Termux and run:

```bash
pkg update && pkg upgrade
pkg install python git
```

**Clone and launch**

```bash
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python main.py
```

### 🪟 Windows

<p align="center">
  <img src="https://cdn.simpleicons.org/windows11/0078D4" width="82" alt="Windows">
</p>

Install Python and Git, then open PowerShell or Git Bash.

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
  <img src="https://cdn.simpleicons.org/apple/FFFFFF" width="76" alt="Apple">
</p>

Install Git and Python 3 if needed:

```bash
brew install python git
```

**Clone and launch**

```bash
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python3 main.py
```

---

## ◈ Commands

| Command | Description |
|:---|:---|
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

**01 — Variables**

```text
name = OmneX
echo name
```

**02 — Mathematics**

```text
2 + 2
10 * 5
100 / 4
2 ** 8
20 // 3
```

**03 — Conditions**

```text
if 10 > 5
if 20 == 20
```

**04 — Loops**

```text
for i in range(5)
```

**05 — Input**

```text
input name Enter your name:
echo name
```

**06 — Filesystem**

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

## ◈ Requirements

- Python 3.10+
- Git
- A terminal

**Dependencies:** No external Python packages required.

---

## ◈ Support the Developer

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rounded&height=155&color=0:09090b,30:292524,60:78350f,100:451a03&text=BUY%20ME%20A%20COFFEE&fontSize=35&fontColor=ffffff&fontAlignY=43&desc=A%20LITTLE%20COFFEE%20GOES%20A%20LONG%20WAY&descSize=12&descColor=FDE68A&descAlignY=72&animation=fadeIn" width="100%">
</p>

<p align="center">
  ☕ <b>Buy the developer a coffee.</b>
  <br>
  <sub>Every project starts with an idea. Sometimes, a coffee helps too, hehe</sub>
</p>

---

## ◈ Developer

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rounded&height=175&color=0:020617,25:111827,50:334155,75:1e293b,100:020617&text=OMNEX&fontSize=72&fontColor=FFFFFF&fontAlignY=43&desc=DEVELOPED%20BY%20OMNEX&descSize=14&descColor=94A3B8&descAlignY=72&animation=fadeIn" width="100%">
</p>

<p align="center">
  <a href="https://github.com/oxcodexx">
    <img src="https://img.shields.io/badge/GitHub-OX--CODEX-181717?style=for-the-badge&logo=github&logoColor=white">
  </a>
</p>

<p align="center">
  <sub>THIS IS A NDEPENDENT PYTHON PROJECT</sub>
</p>

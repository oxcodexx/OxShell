# 🜲 OxShell

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rounded&height=260&color=0:020617,20:111827,45:334155,65:1e293b,85:0f172a,100:020617&text=OxShell&fontSize=105&fontColor=FFFFFF&fontAlignY=42&desc=PYTHON%20POWERED%20COMMAND%20LINE%20ENVIRONMENT&descSize=15&descColor=94A3B8&descAlignY=68&animation=fadeIn" width="100%">
</p>

<p align="center">
  <b>A custom command-line shell built with Python.</b>
  <br>
  A compact terminal environment with its own commands, variables, calculations and filesystem operations.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/BUILT%20BY-OMNEX-111827?style=for-the-badge&logo=github&logoColor=white">
  <img src="https://img.shields.io/badge/POWERED%20BY-PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/VERSION-1.0-334155?style=for-the-badge">
  <img src="https://img.shields.io/badge/STATUS-ACTIVE-166534?style=for-the-badge">
</p>

<p align="center">
  <a href="https://github.com/oxcodexx/OxShell">Repository</a>
  &nbsp; • &nbsp;
  <a href="#installation">Installation</a>
  &nbsp; • &nbsp;
  <a href="#command-reference">Commands</a>
</p>

---

## ◈ Overview

OxShell is a lightweight command-line shell developed in Python.

It provides an interactive environment where users can execute custom commands, manage variables, perform calculations, evaluate comparisons, run basic iterations and interact with the filesystem.

Rather than relying entirely on the system shell, OxShell processes user instructions through its own command-handling logic.

The project explores the fundamentals behind command interpreters and command-line environments.

## ◈ Features

<table>
  <tr>
    <td width="50%">
      <h3>⌘ Command Processing</h3>
      Custom commands handled through an interactive shell.
    </td>
    <td width="50%">
      <h3>▣ Variable Management</h3>
      Create, access and delete stored variables.
    </td>
  </tr>
  <tr>
    <td>
      <h3>∑ Arithmetic Engine</h3>
      Mathematical operations and calculations.
    </td>
    <td>
      <h3>⑂ Conditional Logic</h3>
      Comparisons using different operators.
    </td>
  </tr>
  <tr>
    <td>
      <h3>↻ Range Iteration</h3>
      Basic loops using Python-style ranges.
    </td>
    <td>
      <h3>▤ Filesystem Operations</h3>
      Create, read, copy and remove files.
    </td>
  </tr>
</table>

## ◈ Installation

OxShell requires Python 3.10 or newer.

### Supported Platforms

<p align="center">
  <img src="https://cdn.simpleicons.org/linux/FCC624" width="58" alt="Linux">
  &nbsp;&nbsp;&nbsp;
  <img src="https://upload.wikimedia.org/wikipedia/commons/b/b5/Termux.svg" width="58" alt="Termux">
  &nbsp;&nbsp;&nbsp;
  <img src="https://cdn.simpleicons.org/windows11/0078D4" width="58" alt="Windows">
  &nbsp;&nbsp;&nbsp;
  <img src="https://cdn.simpleicons.org/apple/FFFFFF" width="58" alt="macOS">
</p>

### 1. Linux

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

### 2. Termux / Android

Install the required packages:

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

### 3. Windows

Install Python 3 and Git for Windows.

Make sure Python is added to PATH during installation.

Open PowerShell or Git Bash:

```powershell
git clone https://github.com/oxcodexx/OxShell.git
cd OxShell
python main.py
```

If `python` is not recognized:

```powershell
py main.py
```

### 4. macOS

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

| Command | Description |
|:---|:---|
| `echo` | Display text or a stored variable |
| `x = 10` | Create or update a variable |
| `len` | Return the length of text or a variable |
| `type` | Identify a variable's data type |
| `del` | Delete a stored variable |
| `input` | Read user input |
| `if` | Evaluate comparisons |
| `for` | Iterate over a numeric range |
| `ls` | List files and directories |
| `pwd` | Display the current directory |
| `cd` | Change the working directory |
| `mkdir` | Create a directory |
| `touch` | Create a file |
| `rm` | Remove a file |
| `cat` | Read and display a file |
| `cp` | Copy a file |
| `whoami` | Display the current username |
| `clear` | Clear the terminal |
| `q` | Exit OxShell |

## ◈ Usage

### 01 — Variables

```text
name = OmneX
echo name
```

### 02 — Arithmetic

```text
2 + 2
10 * 5
100 / 4
2 ** 8
20 // 3
```

### 03 — Comparisons

```text
if 10 > 5
if 20 == 20
if 15 != 10
```

### 04 — Loops

```text
for i in range(5)
```

### 05 — User Input

```text
input name Enter your name:
echo name
```

### 06 — Filesystem

```text
pwd
ls
mkdir projects
cd projects
touch hello.txt
```

---

## ◈ Project Architecture

```text
OxShell/
│
├── main.py       # Shell implementation
│
└── README.md     # Project documentation
```

The shell implementation is contained in a single Python file, keeping the project lightweight and straightforward to run.

## ◈ Requirements

| Requirement | Version |
|:---|:---|
| Python | 3.10+ |
| Git | Latest recommended |
| Terminal | Any compatible terminal |
| External dependencies | None |

No third-party Python packages are required.

## ◈ Project Information

| Property | Value |
|:---|:---|
| Project | OxShell |
| Version | 1.0 |
| Language | Python |
| Developer | OmneX |
| Organization | OX-CODEX |
| Repository | oxcodexx/OxShell |

---

## ◈ Developer

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rounded&height=180&color=0:020617,30:1e293b,60:334155,100:020617&text=OMNEX&fontSize=65&fontColor=FFFFFF&fontAlignY=43&desc=BUILDING%20THROUGH%20CODE.&descSize=14&descColor=94A3B8&descAlignY=70&animation=fadeIn" width="100%">
</p>

<p align="center">
  <b>Developed by OmneX</b>
  <br>
  <sub>OX-CODEX · Independent Python Project</sub>
  <br><br>
  <a href="https://github.com/oxcodexx">
    <img src="https://img.shields.io/badge/GitHub-OX--CODEX-181717?style=for-the-badge&logo=github&logoColor=white">
  </a>
</p>

<p align="center">
  <sub>ENGINEERED WITH PYTHON · BUILT BY OMNEX</sub>
</p>

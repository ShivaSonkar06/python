
# 🧰 Multi-Utility Toolkit

### A menu-driven Python toolkit for dates, math, random data, UUIDs, file handling and more

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Version](https://img.shields.io/badge/version-1.0.0-green)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Interface](https://img.shields.io/badge/interface-CLI-orange)


---

## 📖 Table of Contents

- [✨ Overview](#-overview)
- [🚀 Features](#-features)
- [📁 Project Structure](#-project-structure)
- [⚙️ Installation & Setup](#️-installation--setup)
- [▶️ Usage](#️-usage)
- [🗂️ File Handling Module](#️-file-handling-module)
- [🧩 Module Reference](#-module-reference)
- [📝 Logging](#-logging)
- [🛡️ Error Handling & Safety](#️-error-handling--safety)
- [💡 Sample Session](#-sample-session)
- [🎓 Concepts Demonstrated](#-concepts-demonstrated)

---

## ✨ Overview

**Multi-Utility Toolkit** is a command-line application built entirely with Python's **standard library**. It bundles several small utilities behind a clean, numbered menu. Reusable logic lives in the `toolkit` package, while `main.py` handles only the user interface.

> 💡 No third-party packages needed. Just Python and go!

---

## 🚀 Features

| # | Menu Option | What it does | Powered by |
|---|-------------|--------------|------------|
| 1️⃣ | 🕒 **Datetime & Time** | Current time, date difference, custom formats, stopwatch, countdown, working hours | `datetime`, `time` |
| 2️⃣ | 🧮 **Mathematics** | Factorial, compound interest, trigonometry, logarithms, area, unit conversion | `math` |
| 3️⃣ | 🎲 **Random Data** | Random numbers, lists, samples, passwords, OTPs, dice game | `random`, `string` |
| 4️⃣ | 🆔 **UUIDs** | UUID4 and short invoice IDs | `uuid` |
| 5️⃣ | 🗂️ **File Operations** | Create, write, read, append files safely | `os` (custom module) |
| 6️⃣ | 🔍 **Module Explorer** | Inspect any module using `dir()` | `importlib` |
| 7️⃣ | 🚪 **Exit** | Close the toolkit gracefully | — |

---

## 📁 Project Structure

```text
📦 project-root/
├── 🐍 main.py                 # Menu-driven entry point (UI only)
├── 📂 toolkit/                # Reusable utility package
│   ├── 🐍 __init__.py         # Package init, exposes all modules
│   ├── 🕒 datetime_utils.py   # Date & time operations
│   ├── 🧮 math_utils.py       # Math, trig, logs, geometry
│   ├── 🎲 random_utils.py     # Random data & games
│   ├── 🆔 uuid_utils.py       # Unique identifiers
│   ├── 🗂️ file_ops.py         # File handling (custom module)
│   ├── 📏 unit_tools.py       # Unit conversions (custom module)
│   ├── 🔍 explorer.py         # dir()-based module explorer
│   └── 📝 logger_utils.py     # Log writer (custom module)
├── 📂 output/                 # Auto-created: files made via File Operations
└── 📂 logs/                   # Auto-created: toolkit_log.txt
```

---

## ⚙️ Installation & Setup

1. **📥 Get the project**
   ```bash
   git clone YOUR_REPO_URL
   cd PROJECT_FOLDER
   ```

2. **🐍 Check your Python version**
   ```bash
   python --version   # Python 3.8 or newer recommended
   ```

3. **📂 Make sure the layout matches** the structure above. All utility modules must sit inside a folder named `toolkit/`, and `main.py` next to it.

---

## ▶️ Usage

```bash
python main.py
```

You'll be greeted with the main menu:

```text
==========================
Welcome to Multi-Utility Toolkit
==========================
Choose an option:
1. Datetime and Time Operations
2. Mathematical Operations
3. Random Data Generation
4. Generate Unique Identifiers (UUID)
5. File Operations (Custom Module)
6. Explore Module Attributes (dir())
7. Exit
==========================
```

Each submenu includes a **"Back to Main Menu"** option. Press `Ctrl + C` anytime to exit cleanly. 👋

---

## 🗂️ File Handling Module

The heart of this project: `file_ops.py` provides safe file operations, all contained within the `output/` folder.

### 🔧 Available Operations

| Function | Icon | Description | Behaviour |
|----------|------|-------------|-----------|
| `create_file(name)` | 🆕 | Creates an empty file | Raises `FileExistsError` if it already exists |
| `write_file(name, data)` | ✍️ | Writes data to a file | **Overwrites** existing content (creates file if missing) |
| `read_file(name)` | 📖 | Reads the full file content | Raises `FileNotFoundError` if missing |
| `append_file(name, data)` | ➕ | Adds data to the end of a file | Raises `FileNotFoundError` if missing |

### 🔒 Built-in Safety

- 📌 **Sandboxed folder:** every file lives in `output/`, which is created automatically.
- 🧹 **Path sanitising:** only the base name is used (`os.path.basename`), so inputs like `../../secret.txt` can't escape the folder.
- 🚫 **Empty names rejected** with a clear error message.
- 🔤 **UTF-8 encoding** is used for all reads and writes.

### 💻 Quick Example

```python
from toolkit import file_ops as fo

fo.create_file("notes.txt")                  # 🆕 create
fo.write_file("notes.txt", "Hello, world!")  # ✍️ write
fo.append_file("notes.txt", "Second line")   # ➕ append
print(fo.read_file("notes.txt"))             # 📖 read
```

**Output:**
```text
Hello, world!
Second line
```

---

## 🧩 Module Reference

### 🕒 `datetime_utils`
| Function | Purpose |
|----------|---------|
| `current_datetime(fmt)` | Current date/time as a string |
| `parse_date(text)` | Parse `YYYY-MM-DD` into a `datetime` |
| `date_difference(a, b)` | Days between two dates (always positive) |
| `format_date(date, fmt)` | Format a date with custom `strftime` codes |
| `working_hours(start, end)` | Hours between two `HH:MM` times (handles past-midnight shifts) |
| `Stopwatch` | Start/stop timer using `perf_counter()` |
| `countdown(seconds)` | Countdown timer with per-second display |

### 🧮 `math_utils`
| Function | Purpose |
|----------|---------|
| `factorial(n)` | Factorial of a non-negative whole number |
| `compound_interest(P, r, t, n)` | Returns `(total_amount, interest_earned)` |
| `trigonometry(func, value)` | `sin/cos/tan` (degrees) and `asin/acos/atan` |
| `logarithm(func, value)` | `log`, `ln`, `log10`, `log2` |
| `area(shape, *dims)` | Circle, square, rectangle, triangle |

### 📏 `unit_tools`
| Category | Units |
|----------|-------|
| 📐 Length | `mm`, `cm`, `m`, `km`, `inch`, `ft`, `mile` |
| ⚖️ Weight | `mg`, `g`, `kg`, `lb`, `oz` |
| 🌡️ Temperature | `c`, `f`, `k` |

### 🎲 `random_utils`
| Function | Purpose |
|----------|---------|
| `random_number(low, high)` | Random integer in a range |
| `random_list(size, low, high)` | List of random integers |
| `random_sample(data, count)` | Sample without replacement |
| `random_password(length)` | 🔐 Secure password with lower, upper, digit and symbol |
| `random_otp(length)` | 🔢 Secure numeric OTP |
| `dice_game(rounds)` | 🎮 Two-player dice simulation |

### 🆔 `uuid_utils`
| Function | Example output |
|----------|----------------|
| `generate_uuid4()` | `3f2b8c1e-...` |
| `generate_invoice_id()` | `INV-9A4F21C7` |
| `generate_session_id()` | 32-character hex string |

### 🔍 `explorer`
- `explore_module(name)` imports a built-in or toolkit module and returns `dir(module)`. Short names like `file_ops` work too.

---

## 📝 Logging

Every action is recorded in **`logs/toolkit_log.txt`** by `logger_utils.py`:

```text
[2026-12-04 10:15:32] [SESSION] Toolkit started
[2026-12-04 10:15:40] [FILE] Created file notes.txt
[2026-12-04 10:15:48] [MATH] Factorial of 5 = 120
[2026-12-04 10:16:02] [RANDOM] Generated a password of length 8
```

> 🔐 **Privacy note:** generated passwords and OTPs are **never** written to the log, only their length.

---

## 🛡️ Error Handling & Safety

- ✅ **Input validation:** `ask_int()` and `ask_float()` re-prompt until valid input is given.
- ✅ **Central error catching:** submenus catch `ValueError`, `OSError`, `ZeroDivisionError`, `OverflowError` and `RuntimeError`, show a friendly message, and log it.
- ✅ **Graceful exit:** `Ctrl + C` / `EOF` closes the app cleanly and logs the session end.
- ✅ **Secure randomness:** passwords and OTPs use `random.SystemRandom`.

---

## 💡 Sample Session

```text
Mathematical Operations:
1. Calculate Factorial
2. Solve Compound Interest
3. Trigonometric Calculations
4. Area of Geometric Shapes
5. Unit Conversions
6. Back to Main Menu
Enter your choice: 2

Enter principal amount: 1000
Enter rate of interest (in %): 5
Enter time (in years): 2
Total Amount: 1102.50
Compound Interest: 102.50
==========================
```
## Screensort
<img width="745" height="777" alt="Screenshot 2026-12-04 123636" src="https://github.com/user-attachments/assets/3865234f-e3d0-48d8-b0f6-9706148dd393" />
<img width="773" height="803" alt="Screenshot 2026-12-04 123708" src="https://github.com/user-attachments/assets/239d9fc9-8d2f-4756-9083-45ac7b0c3a7a" />

---
## Video


https://github.com/user-attachments/assets/b80be8df-02ef-4200-9880-31d3c023746b





## 🎓 Concepts Demonstrated

- 📦 **Packages & modules** (`__init__.py`, relative imports, `__all__`)
- 🧱 **Separation of concerns** (UI in `main.py`, logic in `toolkit/`)
- 📚 **Standard library usage** (`datetime`, `time`, `math`, `random`, `uuid`, `os`, `importlib`)
- 🗂️ **File I/O** (create, write, read, append with exception handling)
- 🔍 **Introspection** with `dir()`
- 🛡️ **Exception handling** and input validation
- 🏷️ **`if __name__ == "__main__"`** guard for safe imports and self-tests

> 🧪 Each module can also be run on its own for a quick self-test, e.g. `python -m toolkit.file_ops`.

---


### 🌟 Made with Python 🐍 and a love for clean code 🌟

*If you found this project useful, give it a ⭐!*


<p align="center">
  <img src="assets/cover.jpeg" alt="Calculator Commander Cover" width="100%">
</p>

# 🧮 Calculator Commander

**Calculator Commander** is a lightweight, dual-interface Python calculator application. It provides both a sleek, dark-themed **Graphical User Interface (GUI)** built with `tkinter` and a fast **Command-Line Interface (CLI)**, allowing users to perform essential arithmetic and mathematical operations effortlessly with built-in error handling.

## 📸 Screenshots

| Graphical User Interface (GUI) | Command-Line Interface (CLI) |
| :---: | :---: |
| <img src="assets/gui-screenshot.png" alt="GUI Screenshot" width="350"/> | <img src="assets/cli-screenshot.png" alt="CLI Screenshot" width="350"/> |

## ✨ Features

* **Dual Interface:** Choose between a modern desktop GUI (`GUI.py`) or a classic terminal-based CLI (`simple_calculator.py`).
* **6 Core Mathematical Operations:**
  * ➕ **Addition** ($X + Y$)
  * ➖ **Subtraction** ($X - Y$)
  * ✖️ **Multiplication** ($X \times Y$)
  * ➗ **Division** ($X \div Y$)
  * 🔼 **Power** ($X^Y$)
  * √ **Square Root** ($\sqrt{X}$ and $\sqrt{Y}$)
* **Modern Dark UI:** The GUI version features a Catppuccin-inspired dark theme, clean typography, hover/active states, and a dedicated **Clear** button.
* **Robust Error Handling:** Safely handles invalid inputs, division by zero, negative square roots, and overflow errors without crashing.
* **Zero External Dependencies:** Built entirely using Python's standard libraries (`math` and `tkinter`).

## 📁 Project Structure

```text
calculator-commander/
├── assets/
│   ├── cover.png               # Project cover banner
│   ├── gui-screenshot.png      # Screenshot of the Tkinter GUI
│   └── cli-screenshot.png      # Screenshot of the CLI version
├── GUI.py                      # Dark-themed Tkinter GUI version
├── simple_calculator.py        # Interactive Command-Line (CLI) version
└── README.md                   # Project documentation
```

## 🚀 Getting Started

### Prerequisites

Make sure you have **Python 3.x** installed on your system. You can verify your installation by running:

```bash
python --version
```

> **Note:** `tkinter` comes pre-installed with Python on Windows and macOS. If you are on Linux (e.g., Ubuntu/Debian) and encounter a missing module error, install it via:
>
> ```bash
> sudo apt-get install python3-tk
> ```

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/your-osamaelgwely/calculator-commander.git
   ```

2. **Navigate to the project directory:**

   ```bash
   cd calculator-commander
   ```

## 💻 Usage

### 1. Running the GUI Version (Recommended)

Launch the desktop application with:

```bash
python GUI.py
```

* Enter values for **X** and **Y**.
* Click any of the 6 operation buttons to view the result (rounded to 4 decimal places).
* Click **Clear** to reset the fields.

### 2. Running the CLI Version

Launch the terminal version with:

```bash
python simple_calculator.py
```

* Select an operation by entering its corresponding number (`1`–`6`), or enter `0` to exit.
* Input the `X` and `Y` values when prompted to see the calculated result.

## 🛠️ Built With

* **Python 3** – Core programming language
* **Tkinter** – Standard Python GUI toolkit
* **Math Module** – Built-in mathematical functions (`math.pow`, `math.sqrt`)

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork the repository and submit a pull request.

## 📄 License

This project is licensed under the **MIT License**.
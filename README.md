# Python GUI Calculator

A desktop calculator application built with **Python** and **Tkinter**, inspired by the Windows Calculator interface.

## Features
- Basic arithmetic operations: addition (`+`), subtraction (`−`), multiplication (`×`), and division (`÷`)
- Percentage (`%`), square (`x²`), and square root (`²√x`) with negative-input validation
- Sign toggle (`+/-`), backspace (`⌫`), clear entry (`CE`), and clear all (`C`)
- Clean, fixed-size GUI built with Python's standard library (`tkinter` and `math`)

## How to Run
No external packages are required — just Python 3 with Tkinter:

```bash
git clone https://github.com/meshogeorge/calculator.git
cd calculator
python Calculator.py
```

## Tech Stack
- Python 3
- Tkinter
- `math` (standard library)

## Planned Improvements
- Fix the reciprocal (`⅟x`) button mapping so it executes `1 / x` properly.
- Wire up the memory buttons (`MC`, `MR`, `MS`, `M+`, `M−`) to the existing `memory_operation` helper.
- Replace `eval()` with a safer expression parser.
- Add a screenshot/GIF of the app UI.

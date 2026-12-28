# Python GUI Calculator

A desktop calculator built with Python and Tkinter. Includes calculation history, PDF export, and keyboard shortcuts.

## Features
- Basic arithmetic: `+`, `-`, `*`, `/`, `^`, and `%`
- Keyboard support for operators, `Esc` (clear), `Ctrl+H` (history), and `Ctrl+S` (export PDF)
- Popup **View History** window with a Clear History option
- Export history as a **PDF** (via `reportlab`) or `.txt` file

## Requirements
- Python 3.x
- `reportlab` (optional, for PDF export):
  ```bash
  pip install reportlab

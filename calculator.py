import tkinter as tk
from tkinter import filedialog, messagebox

# Store calculation history in a list
history = []


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def power(a, b):
    return a ** b


def remainder(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot find remainder with zero")
    return a % b


def format_number(num):
    """Show whole numbers without .0 (e.g. 5.0 -> 5)."""
    return str(int(num)) if isinstance(num, float) and num.is_integer() else str(num)


def calculate(op_symbol):
    """Read both numbers, run the chosen operation, and save to history."""
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
        "^": power,
        "%": remainder,
    }

    try:
        a = float(entry_first.get())
        b = float(entry_second.get())
    except ValueError:
        result_label.config(text="Error: Enter valid numbers", fg="#c0392b")
        return

    try:
        result = operations[op_symbol](a, b)
        record = f"{format_number(a)} {op_symbol} {format_number(b)} = {format_number(result)}"
        result_label.config(text=f"Result: {format_number(result)}", fg="#1e8449")
        history.append(record)
    except ZeroDivisionError as err:
        result_label.config(text=f"Error: {err}", fg="#c0392b")
    except OverflowError:
        result_label.config(text="Error: Number too large", fg="#c0392b")


def clear_inputs():
    """Clear both number boxes and reset the result label."""
    entry_first.delete(0, tk.END)
    entry_second.delete(0, tk.END)
    result_label.config(text="Result: -", fg="#2c3e50")
    entry_first.focus()


def view_history():
    """Open a popup window displaying all past calculations."""
    win = tk.Toplevel(root)
    win.title("Calculation History")
    win.geometry("340x320")
    win.resizable(False, False)

    tk.Label(win, text="Calculation History", font=("Arial", 13, "bold")).pack(pady=(10, 5))

    listbox = tk.Listbox(win, font=("Consolas", 11), width=35, height=11)
    listbox.pack(padx=15, pady=5)

    if not history:
        listbox.insert(tk.END, "No calculations yet.")
    else:
        for i, item in enumerate(history, start=1):
            listbox.insert(tk.END, f"{i}. {item}")

    def clear_history():
        history.clear()
        listbox.delete(0, tk.END)
        listbox.insert(tk.END, "No calculations yet.")

    tk.Button(win, text="Clear History", command=clear_history, bg="#e74c3c", fg="white").pack(pady=8)


def download_pdf():
    """Save calculation history as a PDF (requires reportlab)."""
    if not history:
        messagebox.showinfo("Empty History", "There are no calculations to export yet.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf"), ("Text files", "*.txt")],
        initialfile="calculator_history.pdf",
    )
    if not file_path:
        return

    # If the user chose a .txt file, save directly with built-in Python
    if file_path.endswith(".txt"):
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("Calculator History\n" + "=" * 25 + "\n")
            for i, item in enumerate(history, start=1):
                f.write(f"{i}. {item}\n")
        messagebox.showinfo("Saved", f"History saved to:\n{file_path}")
        return

    # Save as PDF using reportlab
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas
    except ImportError:
        messagebox.showwarning(
            "Library Missing",
            "To export as PDF, install reportlab first:\n\npip install reportlab\n\n"
            "Or choose 'Text files (*.txt)' in the save dialog.",
        )
        return

    c = canvas.Canvas(file_path, pagesize=letter)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 750, "Calculator History")

    c.setFont("Helvetica", 12)
    y = 715
    for i, item in enumerate(history, start=1):
        c.drawString(50, y, f"{i}. {item}")
        y -= 22
        if y < 50:  # Start a new page if full
            c.showPage()
            c.setFont("Helvetica", 12)
            y = 750

    c.save()
    messagebox.showinfo("Saved", f"PDF saved successfully:\n{file_path}")


# --- Main Window Setup ---
root = tk.Tk()
root.title("Python Calculator")
root.geometry("320x360")
root.resizable(False, False)
root.configure(bg="#f4f6f8")

tk.Label(root, text="Python Calculator", font=("Arial", 16, "bold"), bg="#f4f6f8", fg="#2c3e50").pack(pady=12)

# Input fields
input_frame = tk.Frame(root, bg="#f4f6f8")
input_frame.pack(pady=5)

tk.Label(input_frame, text="First number:", bg="#f4f6f8", font=("Arial", 10)).grid(row=0, column=0, sticky="e", padx=5, pady=4)
entry_first = tk.Entry(input_frame, width=16, font=("Arial", 11))
entry_first.grid(row=0, column=1, padx=5, pady=4)

tk.Label(input_frame, text="Second number:", bg="#f4f6f8", font=("Arial", 10)).grid(row=1, column=0, sticky="e", padx=5, pady=4)
entry_second = tk.Entry(input_frame, width=16, font=("Arial", 11))
entry_second.grid(row=1, column=1, padx=5, pady=4)

# Operation buttons (+, -, *, /, ^, %)
btn_frame = tk.Frame(root, bg="#f4f6f8")
btn_frame.pack(pady=10)

ops = ["+", "-", "*", "/", "^", "%"]
for index, op in enumerate(ops):
    btn = tk.Button(
        btn_frame,
        text=op,
        width=5,
        height=2,
        font=("Arial", 12, "bold"),
        bg="#3498db",
        fg="white",
        command=lambda symbol=op: calculate(symbol),
    )
    btn.grid(row=index // 3, column=index % 3, padx=4, pady=4)

# Result display
result_label = tk.Label(root, text="Result: -", font=("Arial", 13, "bold"), bg="#f4f6f8", fg="#2c3e50")
result_label.pack(pady=8)

# Bottom action buttons
action_frame = tk.Frame(root, bg="#f4f6f8")
action_frame.pack(pady=6)

tk.Button(action_frame, text="Clear", width=9, command=clear_inputs, bg="#95a5a6", fg="white").grid(row=0, column=0, padx=3)
tk.Button(action_frame, text="View History", width=11, command=view_history, bg="#2ecc71", fg="white").grid(row=0, column=1, padx=3)
tk.Button(action_frame, text="Download PDF", width=12, command=download_pdf, bg="#9b59b6", fg="white").grid(row=0, column=2, padx=3)


# --- Keyboard Support ---
def handle_key(event):
    if event.char in ("+", "-", "*", "/", "^", "%"):
        calculate(event.char)
        return "break"  # stop the symbol from typing into the number box

root.bind("<Key>", handle_key)
root.bind("<Escape>", lambda e: clear_inputs())
root.bind("<Control-h>", lambda e: view_history())
root.bind("<Control-s>", lambda e: download_pdf())

entry_first.focus()
root.mainloop()

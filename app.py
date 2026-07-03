import tkinter as tk
from tkinter import messagebox, filedialog
import numpy as np


# ==========================
# MAIN WINDOW
# ==========================

root = tk.Tk()
root.title("Matrix Operations Tool Pro")
root.geometry("1100x750")
root.configure(bg="#1e1e1e")

FONT = ("Segoe UI", 11)


# ==========================
# STATUS BAR FUNCTION
# ==========================

def update_status(text):
    status_var.set(text)


# ==========================
# MATRIX PARSER
# ==========================

def parse_matrix(text_widget):
    """
    Convert text input into NumPy matrix.

    Example:
    1 2 3
    4 5 6
    """

    try:
        lines = text_widget.get("1.0", tk.END).strip().split("\n")

        matrix = []

        for line in lines:
            row = [float(x) for x in line.split()]
            matrix.append(row)

        return np.array(matrix)

    except Exception:
        raise ValueError(
            "Invalid Matrix Format!\n\n"
            "Example:\n"
            "1 2 3\n"
            "4 5 6"
        )


# ==========================
# RESULT DISPLAY
# ==========================

def display_result(result):

    result_box.config(state="normal")

    result_box.delete("1.0", tk.END)

    if isinstance(result, np.ndarray):
        result_box.insert(tk.END, np.array2string(result))
    else:
        result_box.insert(tk.END, str(result))

    result_box.config(state="disabled")

    update_status("Operation completed successfully.")


# ==========================
# ERROR HANDLER
# ==========================

def show_error(error_message):
    messagebox.showerror("Error", error_message)
    update_status("Error occurred.")


# ==========================
# COPY RESULT
# ==========================

def copy_result():

    try:
        data = result_box.get("1.0", tk.END)

        root.clipboard_clear()
        root.clipboard_append(data)

        messagebox.showinfo(
            "Copied",
            "Result copied to clipboard."
        )

        update_status("Result copied.")

    except Exception as e:
        show_error(str(e))


# ==========================
# SAVE RESULT
# ==========================

def save_result():

    try:

        result_text = result_box.get("1.0", tk.END)

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if file_path:

            with open(file_path, "w") as file:
                file.write(result_text)

            messagebox.showinfo(
                "Saved",
                "Result saved successfully."
            )

            update_status("Result saved.")

    except Exception as e:
        show_error(str(e))

# ==========================
# MATRIX OPERATIONS
# ==========================

def add_matrices():

    try:
        A = parse_matrix(matrix_a_text)
        B = parse_matrix(matrix_b_text)

        if A.shape != B.shape:
            raise ValueError(
                "Matrices must have the same dimensions for addition."
            )

        result = A + B

        display_result(result)

    except Exception as e:
        show_error(str(e))


def subtract_matrices():

    try:
        A = parse_matrix(matrix_a_text)
        B = parse_matrix(matrix_b_text)

        if A.shape != B.shape:
            raise ValueError(
                "Matrices must have the same dimensions for subtraction."
            )

        result = A - B

        display_result(result)

    except Exception as e:
        show_error(str(e))


def multiply_matrices():

    try:
        A = parse_matrix(matrix_a_text)
        B = parse_matrix(matrix_b_text)

        if A.shape[1] != B.shape[0]:
            raise ValueError(
                "Columns of Matrix A must equal rows of Matrix B."
            )

        result = np.matmul(A, B)

        display_result(result)

    except Exception as e:
        show_error(str(e))


# ==========================
# TRANSPOSE
# ==========================

def transpose_a():

    try:

        A = parse_matrix(matrix_a_text)

        result = A.T

        display_result(result)

    except Exception as e:
        show_error(str(e))


def transpose_b():

    try:

        B = parse_matrix(matrix_b_text)

        result = B.T

        display_result(result)

    except Exception as e:
        show_error(str(e))


# ==========================
# DETERMINANT
# ==========================

def determinant_a():

    try:

        A = parse_matrix(matrix_a_text)

        if A.shape[0] != A.shape[1]:
            raise ValueError(
                "Matrix A must be square."
            )

        result = np.linalg.det(A)

        display_result(round(result, 4))

    except Exception as e:
        show_error(str(e))


def determinant_b():

    try:

        B = parse_matrix(matrix_b_text)

        if B.shape[0] != B.shape[1]:
            raise ValueError(
                "Matrix B must be square."
            )

        result = np.linalg.det(B)

        display_result(round(result, 4))

    except Exception as e:
        show_error(str(e))


# ==========================
# MATRIX INFO
# ==========================

def matrix_info():

    try:

        A = parse_matrix(matrix_a_text)

        info = f"""
Matrix Information

Rows      : {A.shape[0]}
Columns   : {A.shape[1]}
Shape     : {A.shape}
Size      : {A.size}
Datatype  : {A.dtype}
"""

        display_result(info)

    except Exception as e:
        show_error(str(e))


# ==========================
# CLEAR ALL
# ==========================

def clear_all():

    matrix_a_text.delete("1.0", tk.END)

    matrix_b_text.delete("1.0", tk.END)

    result_box.config(state="normal")
    result_box.delete("1.0", tk.END)
    result_box.config(state="disabled")

    update_status("Cleared.")

# ==========================
# LOAD SAMPLE DATA
# ==========================

def load_sample():

    matrix_a_text.delete("1.0", tk.END)
    matrix_b_text.delete("1.0", tk.END)

    matrix_a_text.insert(
        tk.END,
        "1 2 3\n4 5 6\n7 8 9"
    )

    matrix_b_text.insert(
        tk.END,
        "9 8 7\n6 5 4\n3 2 1"
    )

    update_status("Sample matrix loaded.")


# ==========================
# EXIT APPLICATION
# ==========================

def exit_app():

    answer = messagebox.askyesno(
        "Exit",
        "Do you really want to exit?"
    )

    if answer:
        root.destroy()


# ==========================
# ABOUT PROJECT
# ==========================

def show_about():

    messagebox.showinfo(
        "About",
        "Matrix Operations Tool Pro\n\n"
        "Developed using Python, NumPy and Tkinter.\n"
        "Supports Addition, Subtraction,\n"
        "Multiplication, Transpose and Determinant."
    )

# ==========================
# MENU BAR
# ==========================

menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Save Result", command=save_result)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)

menu_bar.add_cascade(label="File", menu=file_menu)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=show_about)

menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)


# ==========================
# TITLE
# ==========================

title_label = tk.Label(
    root,
    text="Matrix Operations Tool Pro",
    font=("Segoe UI", 20, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title_label.pack(pady=15)


# ==========================
# MAIN FRAME
# ==========================

main_frame = tk.Frame(root, bg="#1e1e1e")
main_frame.pack(fill="both", expand=True, padx=15)


# ==========================
# MATRIX A
# ==========================

frame_a = tk.Frame(main_frame, bg="#1e1e1e")
frame_a.grid(row=0, column=0, padx=10)

label_a = tk.Label(
    frame_a,
    text="Matrix A",
    font=("Segoe UI", 12, "bold"),
    bg="#1e1e1e",
    fg="white"
)

label_a.pack()

matrix_a_text = tk.Text(
    frame_a,
    width=30,
    height=12,
    font=FONT
)

matrix_a_text.pack()


# ==========================
# MATRIX B
# ==========================

frame_b = tk.Frame(main_frame, bg="#1e1e1e")
frame_b.grid(row=0, column=1, padx=10)

label_b = tk.Label(
    frame_b,
    text="Matrix B",
    font=("Segoe UI", 12, "bold"),
    bg="#1e1e1e",
    fg="white"
)

label_b.pack()

matrix_b_text = tk.Text(
    frame_b,
    width=30,
    height=12,
    font=FONT
)

matrix_b_text.pack()


# ==========================
# BUTTON FRAME
# ==========================

button_frame = tk.Frame(
    root,
    bg="#1e1e1e"
)

button_frame.pack(pady=15)


# Row 1

tk.Button(
    button_frame,
    text="Add",
    width=15,
    command=add_matrices
).grid(row=0, column=0, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Subtract",
    width=15,
    command=subtract_matrices
).grid(row=0, column=1, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Multiply",
    width=15,
    command=multiply_matrices
).grid(row=0, column=2, padx=5, pady=5)


# Row 2

tk.Button(
    button_frame,
    text="Transpose A",
    width=15,
    command=transpose_a
).grid(row=1, column=0, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Transpose B",
    width=15,
    command=transpose_b
).grid(row=1, column=1, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Matrix Info",
    width=15,
    command=matrix_info
).grid(row=1, column=2, padx=5, pady=5)


# Row 3

tk.Button(
    button_frame,
    text="Determinant A",
    width=15,
    command=determinant_a
).grid(row=2, column=0, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Determinant B",
    width=15,
    command=determinant_b
).grid(row=2, column=1, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Load Sample",
    width=15,
    command=load_sample
).grid(row=2, column=2, padx=5, pady=5)


# Row 4

tk.Button(
    button_frame,
    text="Copy Result",
    width=15,
    command=copy_result
).grid(row=3, column=0, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Clear",
    width=15,
    command=clear_all
).grid(row=3, column=1, padx=5, pady=5)

tk.Button(
    button_frame,
    text="Exit",
    width=15,
    command=exit_app
).grid(row=3, column=2, padx=5, pady=5)


# ==========================
# RESULT SECTION
# ==========================

result_label = tk.Label(
    root,
    text="Result",
    font=("Segoe UI", 12, "bold"),
    bg="#1e1e1e",
    fg="white"
)

result_label.pack()

result_box = tk.Text(
    root,
    width=90,
    height=10,
    font=FONT,
    state="disabled"
)

result_box.pack(pady=10)


# ==========================
# STATUS BAR
# ==========================

status_var = tk.StringVar()
status_var.set("Ready")

status_bar = tk.Label(
    root,
    textvariable=status_var,
    bd=1,
    relief=tk.SUNKEN,
    anchor="w"
)

status_bar.pack(
    side=tk.BOTTOM,
    fill=tk.X
)


# ==========================
# START APP
# ==========================

root.mainloop()
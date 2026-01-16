import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Calculadora")
root.geometry("300x450")
root.resizable(False, False)

# Colores
color_texto = "#000000"
color_boton = "#e0e0e0"
color_boton_igual = "#4caf50"
color_boton_clear = "#f44336"

# Pantalla
screen_text = tk.StringVar()
screen_label = tk.Label(
    root, textvariable=screen_text, font=("Arial", 30),
    bg="white", fg=color_texto, anchor="e", padx=10
)
screen_label.grid(row=0, column=0, columnspan=4, sticky="we", pady=10)

expression = ""

# Funciones
def press(valor):
    global expression
    expression += str(valor)
    screen_text.set(expression)

def equalpress():
    global expression
    try:
        result = str(eval(expression))
        screen_text.set(result)
        expression = result
    except:
        messagebox.showerror("Error", "Entrada no válida")
        screen_text.set("")
        expression = ""

def clear():
    global expression
    screen_text.set("")
    expression = ""

# Botones
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("+",4,2)
]

for (text, row, col) in buttons:
    tk.Button(
        root, text=text, font=("Arial",18),
        bg=color_boton, fg=color_texto,
        command=lambda t=text: press(t)
    ).grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

# Botón igual
tk.Button(
    root, text="=", font=("Arial",18),
    bg=color_boton_igual, fg="white",
    command=equalpress
).grid(row=4, column=3, padx=5, pady=5, sticky="nsew")

# Botón limpiar
tk.Button(
    root, text="C", font=("Arial",18),
    bg=color_boton_clear, fg="white",
    command=clear
).grid(row=5, column=0, columnspan=4, padx=5, pady=5, sticky="nsew")

# Ajuste de filas y columnas
for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()
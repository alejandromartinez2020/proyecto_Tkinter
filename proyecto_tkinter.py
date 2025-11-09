import tkinter as tk
from tkinter import ttk, messagebox

# --- Funciones de conversión ---
def convertir():
    try:
        valor = float(entry_valor.get())
        categoria = combo_categoria.get()
        origen = combo_origen.get()
        destino = combo_destino.get()

        if categoria == "Longitud":
            factores = {
                "Metros": 1,
                "Kilómetros": 1000,
                "Centímetros": 0.01,
                "Milímetros": 0.001,
                "Pulgadas": 0.0254,
                "Pies": 0.3048
            }
            resultado = valor * factores[origen] / factores[destino]

        elif categoria == "Peso":
            factores = {
                "Gramos": 1,
                "Kilogramos": 1000,
                "Libras": 453.592,
                "Onzas": 28.3495
            }
            resultado = valor * factores[origen] / factores[destino]

        elif categoria == "Temperatura":
            resultado = convertir_temperatura(valor, origen, destino)
        else:
            messagebox.showwarning("Advertencia", "Seleccione una categoría válida")
            return

        label_resultado.config(text=f"Resultado: {resultado:.2f} {destino}")

    except ValueError:
        messagebox.showerror("Error", "Ingrese un número válido.")


def convertir_temperatura(valor, origen, destino):
    # Primero, convierte a Celsius
    if origen == "Celsius":
        celsius = valor
    elif origen == "Fahrenheit":
        celsius = (valor - 32) * 5/9
    elif origen == "Kelvin":
        celsius = valor - 273.15

    # Luego, convierte desde Celsius a destino
    if destino == "Celsius":
        return celsius
    elif destino == "Fahrenheit":
        return celsius * 9/5 + 32
    elif destino == "Kelvin":
        return celsius + 273.15


def actualizar_opciones(event):
    categoria = combo_categoria.get()

    if categoria == "Longitud":
        opciones = ["Metros", "Kilómetros", "Centímetros", "Milímetros", "Pulgadas", "Pies"]
    elif categoria == "Peso":
        opciones = ["Gramos", "Kilogramos", "Libras", "Onzas"]
    elif categoria == "Temperatura":
        opciones = ["Celsius", "Fahrenheit", "Kelvin"]
    else:
        opciones = []

    combo_origen["values"] = opciones
    combo_destino["values"] = opciones

    if opciones:
        combo_origen.current(0)
        combo_destino.current(1)


# --- Interfaz gráfica ---
root = tk.Tk()
root.title("Conversor de Unidades")
root.geometry("400x320")
root.resizable(False, False)

# Título
tk.Label(root, text="Conversor de Unidades", font=("Arial", 16, "bold")).pack(pady=10)

# Categoría
tk.Label(root, text="Categoría:").pack()
combo_categoria = ttk.Combobox(root, values=["Longitud", "Peso", "Temperatura"], state="readonly")
combo_categoria.pack()
combo_categoria.bind("<<ComboboxSelected>>", actualizar_opciones)

# Unidad de origen
tk.Label(root, text="Unidad de origen:").pack()
combo_origen = ttk.Combobox(root, state="readonly")
combo_origen.pack()

# Unidad de destino
tk.Label(root, text="Unidad de destino:").pack()
combo_destino = ttk.Combobox(root, state="readonly")
combo_destino.pack()

# Valor
tk.Label(root, text="Valor a convertir:").pack()
entry_valor = tk.Entry(root)
entry_valor.pack(pady=5)

# Botón convertir
tk.Button(root, text="Convertir", command=convertir, bg="#6c63ff", fg="white", font=("Arial", 10, "bold")).pack(pady=10)

# Resultado
label_resultado = tk.Label(root, text="Resultado: ", font=("Arial", 12))
label_resultado.pack(pady=5)

# Ejecutar la app
root.mainloop()
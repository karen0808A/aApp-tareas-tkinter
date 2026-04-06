import tkinter as tk
from tkinter import messagebox

# Lista para almacenar tareas
tareas = []

# Función para actualizar la lista visual
def actualizar_lista():
    lista_tareas.delete(0, tk.END)
    for tarea in tareas:
        lista_tareas.insert(tk.END, tarea)

# Añadir tarea
def agregar_tarea(event=None):
    tarea = entrada.get()
    if tarea != "":
        tareas.append("🟡 " + tarea)
        entrada.delete(0, tk.END)
        actualizar_lista()
    else:
        messagebox.showwarning("Advertencia", "Escribe una tarea")

# Marcar como completada
def completar_tarea(event=None):
    try:
        indice = lista_tareas.curselection()[0]
        tarea = tareas[indice]
        if not tarea.startswith("✅"):
            tareas[indice] = "✅ " + tarea[2:]
        actualizar_lista()
    except:
        messagebox.showwarning("Advertencia", "Selecciona una tarea")

# Eliminar tarea
def eliminar_tarea(event=None):
    try:
        indice = lista_tareas.curselection()[0]
        tareas.pop(indice)
        actualizar_lista()
    except:
        messagebox.showwarning("Advertencia", "Selecciona una tarea")

# Crear ventana
ventana = tk.Tk()
ventana.title("Gestión de Tareas")
ventana.geometry("400x400")

# Campo de entrada
entrada = tk.Entry(ventana, width=30)
entrada.pack(pady=10)

# Botones
btn_agregar = tk.Button(ventana, text="Agregar Tarea", command=agregar_tarea)
btn_agregar.pack(pady=5)

btn_completar = tk.Button(ventana, text="Completar Tarea", command=completar_tarea)
btn_completar.pack(pady=5)

btn_eliminar = tk.Button(ventana, text="Eliminar Tarea", command=eliminar_tarea)
btn_eliminar.pack(pady=5)

# Lista de tareas
lista_tareas = tk.Listbox(ventana, width=40, height=10)
lista_tareas.pack(pady=10)

# Atajos de teclado
ventana.bind("<Return>", agregar_tarea)   # Enter = agregar
ventana.bind("<c>", completar_tarea)     # C = completar
ventana.bind("<Delete>", eliminar_tarea) # Suprimir = eliminar
ventana.bind("<Escape>", lambda e: ventana.destroy()) # ESC = cerrar

# Ejecutar
ventana.mainloop()
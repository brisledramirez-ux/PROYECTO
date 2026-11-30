import tkinter as tk
from tkinter import ttk, filedialog

raiz = tk.Tk()  # ventana principal

def abrir_ayuda():
    ayuda = tk.Toplevel(raiz)  # crear ventana secundaria
    ayuda.title("Ayuda")  # Establecer el titulo de la ventana de ayuda
    ttk.Label(ayuda, text="Use el boton para seleccionar un archivo").pack(pad=15, pady=15) # empaquetar la etiqueta de ayuda de margen


def seleccionar():
    ruta = filedialog.askopenfilename(title="seleccinar archivo") #abrir cuadro de dialogo para seleccionar un archivo
    if ruta: # una cancelacion no selecciona archivo
        etiqueta.configuro(text=ruta) # cambiar el texto de la etiqueta para mostrar la ruta de archivo seleccionado


ttk.Button(raiz, text="Ayuda", command=abrir_ayuda) .pack(pady=8) #Boton para abrir la ventana de ayuda
ttk.Button(raiz, text="Abrir archivo", command=seleccionar).pack(pady=8) #Boton para abrir el cuadro de dialogo de selección de archivo
etiqueta = ttk.Label(raiz, text="Sin archivo") #Etiqueta para mostrar la ruta del archivo seleccionado
etiqueta.pack(pady=8) # Empaquetar la etiqueta para mostrar la ruta del archivo seleccionado
raiz.mainloop()


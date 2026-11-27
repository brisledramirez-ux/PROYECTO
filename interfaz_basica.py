import tkinter as tk        # importa la libreria tkinder
from tkinter import ttk     # imorta ttk para widgets

# crear la ventana principal
ventana = tk.Tk()          # crear una ventana raiz

ventana.title("Mi primera ventana")   # texto de la barra de titulo
ventana.geometry("400x250") # ancho de 400 y alto de 250 pixeles
ventana.resizable(True, True)       # permtir cambiar el ancho, no el alto

ventana.mainloop()  # atender clics  y redibujados hasta cerrar


import tkinter as tk
from tkinter import ttk

ventana = tk.Tk()
ventana.geometry("300x250")


lbnombre = ttk.Label(ventana, text="Nombre:")
lbnombre.place(x=30, y=30)
tbNombre = ttk.Entry(ventana)
tbNombre.place(x=120, y=30)

lbEdad = ttk.Label(ventana, text="Edad:")
lbEdad.place(x=30, y=70)
tbEdad = ttk.Entry(ventana)
tbEdad.place(x=120, y=70)

lbFecha = ttk.Label(ventana, text="Fecha Nac.:")
lbFecha.place(x=30, y=110)
tbFecha = ttk.Entry(ventana)
tbFecha.place(x=120, y=110)

btnAceptar = ttk.Button(ventana, text="Aceptar")
btnAceptar.place(x=50, y=160)

btnCancelar = ttk.Button(ventana, text="Cancelar")
btnCancelar.place(x=150, y=160)

btnEdad = ttk.Button(ventana, text="Edad")
btnEdad.place(x=50, y=200)

btnFecha = ttk.Button(ventana, text="Fecha Nac.")
btnFecha.place(x=150, y=200)

ventana.mainloop()

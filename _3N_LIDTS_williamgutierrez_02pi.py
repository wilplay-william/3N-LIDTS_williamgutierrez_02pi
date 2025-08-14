from pydoc import plain
from tkinter import*
import tkinter as ttk

ventana = Tk()
ventana.title("hola mundo tkinter")
ventana.geometry("420x420")
boton = ttk.Button(text="hola mundo 3!!")
boton.place(x=120,y=140)
Etiqueta1= ttk.Label(ventana,text ="ingresa nombre:")
Etiqueta1 .place(x=120,y=100)
entrada =ttk.Entry()
entrada.place(x=120,y=160,width=200)


ventana.mainloop()


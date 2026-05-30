from tkinter import *
ventana = Tk()
ventana.title("SIMS - Sistema Hospitalario")
ventana.geometry("600x400")
titulo = Label(
    ventana,
    text="SISTEMA INTEGRAL DE INFORMACIÓN MÉDICA",
    font=("Arial",18,"bold")
)
titulo.pack(pady=20)
subtitulo = Label(
    ventana,
    text="Centro de Registro Clínico",
    font=("Arial",12)
)
subtitulo.pack()
def ingresar():
    print("Bienvenido al sistema hospitalario")
boton_ingresar = Button(
    ventana,
    text="Ingresar al Sistema",
    font=("Arial",12),
    command=ingresar
)
boton_ingresar.pack(pady=30)
ventana.mainloop()
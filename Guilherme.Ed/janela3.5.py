from tkinter import *

def mostrar_resultado():
    n1 = campo_entrada1.get()
    n2 = campo_entrada2.get()
    resultado.config(text=f"{int(n1) + int(n2)}")

janela = Tk()

janela.title("Entrada de Dados")

janela.geometry("500x500")

campo_entrada1 = Entry(janela, width = 30)
campo_entrada1.pack(pady= 30)

campo_entrada2 = Entry(janela, width = 30)
campo_entrada2.pack(pady= 50)


botao1 = Button(janela, text="clique", command=mostrar_resultado)
botao1.pack()

resultado = Label(janela, text= "Resultado")
resultado.pack(pady = 20)

janela.mainloop()
from tkinter import *

def mostrar_resultado():
    texto = campo_entrada.get()
    resultado.config(text=f"{texto}")

janela = Tk()

janela.title("Entrada de Dados")

janela.geometry("500x500")

campo_entrada = Entry(janela, width = 30)
campo_entrada.pack(pady= 30)

botao1 = Button(janela, text="clique", command=mostrar_resultado)
botao1.pack()

resultado = Label(janela, text= "Resultado")
resultado.pack(pady = 20)

janela.mainloop()
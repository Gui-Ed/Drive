from tkinter import *

#criaçao do objeto janela - instanciando a class Tk
janela = Tk()

#modifica titulo da janela
janela.title("GECO")

#tamanho inicial da janela
janela.geometry("500x500")

#componente para texto
rotulo = Label(janela,text="The World", font=("Arial", 20, "bold"), fg="red", bg="black")
rotulo.pack()


botao = Button(janela,text="Clique")
botao.pack()

#funçao para inicializar a janela
janela.mainloop()
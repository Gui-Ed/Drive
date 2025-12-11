from tkinter import *

def calcular():
    horas_trabalhadas = int(entry_horas_trabalhadas.get())
    valor_hora = float(entry_valor_hora.get())
    salario_bruto = valor_hora * horas_trabalhadas
    desconto = salario_bruto * 0.11
    salario_liquido = salario_bruto - desconto
    resultado = (
        f"Nome: {entry_nome.get()}\n"
        f"Salario Bruto: R${salario_bruto:.2f}\n"
        f"Desconto: R${desconto:.2f}"
        f"Salario Liquido: R${salario_liquido:.2f}"
    )
    label_resultado.config(text=resultado)

janela = Tk()

janela.title("Folha de Pagamento")
janela.geometry("500x500")

label_nome = Label(janela, text="Nome :")
label_nome.pack(anchor="w", padx= 10, pady = 10)

entry_nome = Entry(janela, width= 30)
entry_nome.pack(anchor= "w", pady= 10)

label_horas_trabalhadas = Label(janela, text="Horas Trabalhadas :")
label_horas_trabalhadas.pack(anchor="w", padx= 10, pady= 10)

entry_horas_trabalhadas = Entry(janela, width= 30)
entry_horas_trabalhadas.pack(anchor= "w", pady= 10)

label_valor_hora = Label(janela, text="Valor Hora :")
label_valor_hora.pack(anchor="w", padx= 10, pady = 10)

entry_valor_hora = Entry(janela, width= 30)
entry_valor_hora.pack(anchor= "w", pady= 10)

botao_calcular = Button(janela, text="Calcular", command= calcular)
botao_calcular.pack(anchor="w", padx = 10, pady = 10)

label_resultado = Label(janela, text="")
label_resultado.pack(anchor= "w", padx= 10,pady= 10)

janela.mainloop()
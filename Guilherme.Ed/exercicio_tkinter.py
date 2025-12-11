from tkinter import *

def processamento():
    calorias_por_porcao = int(entry_calorias_por_porcao.get())
    porcoes_por_dia = int(entry_porcoes_por_dia.get())
    dias_no_mes = int(entry_dias_no_mes.get())

    calorias_diarias = calorias_por_porcao * porcoes_por_dia
    calorias_mensais = calorias_diarias * dias_no_mes

    resultado = (
        f"Calorias por porção: {entry_calorias_por_porcao.get()}\n"
        f"Calorias_diarias: {calorias_diarias}\n"
        f"calorias_mensais: {calorias_mensais}"
    )
    
    label_resultado.config(text=resultado)


janela = Tk()

janela.title("Consumo Calorico Mensal")
janela.geometry("500x500")

#Calorias por porção
label_calorias_por_porcao = Label(janela, text="Calorias por porção :")
label_calorias_por_porcao.pack(anchor="w", padx= 10, pady= 10)

entry_calorias_por_porcao = Entry(janela, width= 50)
entry_calorias_por_porcao.pack(anchor="w", pady= 10)

#Porções_por_dia
label_porcoes_por_dia = Label(janela, text="Porções por dia :")
label_porcoes_por_dia.pack(anchor="w", padx= 10, pady = 10)

entry_porcoes_por_dia = Entry(janela, width= 30)
entry_porcoes_por_dia.pack(anchor= "w", pady= 10)

#Dias no mês
label_dias_no_mes = Label(janela, text="Dias no mês :")
label_dias_no_mes.pack(anchor="w", padx= 10, pady = 10)

entry_dias_no_mes = Entry(janela, width= 30)
entry_dias_no_mes.pack(anchor= "w", pady= 10)

botao_processamento = Button(janela, text="Processamento", command= processamento)
botao_processamento.pack(anchor="w", padx = 10, pady = 10)

label_resultado = Label(janela, text="")
label_resultado.pack(anchor= "w", padx= 10,pady= 10)

janela.mainloop()
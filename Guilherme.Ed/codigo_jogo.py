from tkinter import *
#cena a ser mudada indice 10 /pq tem maos gigantes ?

#muitos furos
#como ele sabe que a familha esta viva ?/ a base do pq sim

#variavel cenas responsavel por armazenar o dicionarios e imgs
cenas = [
    {#0
        "texto": "Você acordou em um laboratório destruído...",
        "imagem": "acord1.png",
    },
    {#1
        "texto": "Você deu de cara com uma porta e uma tubulação. Deseja entrar por qual?",
        "imagem": "cena1.png",
        "opcoes": [
            {"texto": "Entrar pela porta", "prox": 18}, 
            {"texto": "Entrar pela tubulação", "prox": 2}
        ]
    },
    {#2
        "texto": "Você entrou pela tubulação e encontrou um corredor escuro. Deseja ir para qual lado?",
        "imagem": "cena.png",
        "opcoes": [
            {"texto": "Seguir pela direita", "prox": 3},
            {"texto": "Seguir pela esquerda", "prox": 4}
        ]
    },
    {#3
        "texto": "Você deu de cara com uma parede sem saída!",
        "imagem": "parede.png",
        "opcoes": [{"texto": "Voltar", "prox": 2}]
    },
    
    {#4
        "texto": "Você achou a luz! Mas é necessário sobrevivência. Deseja procurar vagalumes ou frutas (fonte de alimento)?",
        "imagem": "cena.esquerda.png",
        "opcoes": [
            {"texto": "Caçar frutas", "prox": 5},
            {"texto": "Caçar vagalumes", "prox": 7}
        ]
    },
    {#5
        "texto": "Você decidiu comer as frutas, porém, o céu está escurecendo, você precisa se abrigar.",
        "imagem": "cena.frutinha.png"
        
    },
    {#6
        "texto": "O céu começou  a escurecer mais, decida um lugar para de esconder!!",
        "imagem": "cena.escolha.mansao.png",
        "opcoes": [
            {"texto": "ir para uma mansão misteriosa", "prox": 8},
            {"texto": "ir para um barraco duvidoso", "prox": 9}
        ]
    },
    {#7
        "texto": "Voce decidiu caçar os vagalumes, mas o céu está escurecendo, ache um abrigo.",
        "imagem": "cena.vagalume.png",
        "opcoes": [
            {"texto": "Avançar", "prox": 6}
        ]
    },
    #parece que ele saiu da mansão de boa
    {#8
        "texto": "Voce foi amassado pela mansão!",
        "imagem": "cena.escolha.mansao.png",
        "morte": True
    },
    {#9
        "texto":"Você conseguiu se esconder no barraco! Agora só esperar a chuva passar..",
        "imagem":'cena.barraquinho.png'
    },
    {#10
        "texto": "Assim que a chuva passou, você saiu do barraco e ele caiu em pedaços! || E já está escurecendo, vamos procurar um lugar para dormir.",
        "imagem": "cena.casa.destruida.png"
    },
    {#11
        "texto": "Começou a anoitecer, e você pode dormir em uma das árvores, escolha.",
        "imagem": "cena.arvore.tronco.png",
        "opcoes": [
            {"texto": "Arvore", "prox": 13},
            {"texto": "tronco", "prox": 12}
            ]
    },
    {#12
        "texto": "Você foi envenenado por uma escorpiranha!",
        "imagem": "cena.escorpiranha.png",
        "morte": True
    },
    #pq ele tem que sair durante a noite ?
    {#13
        "texto": "Você conseguiu descansar durante a noite.",
        "imagem": "mimi.png"
    },
    {#14
        "texto": "Você acordou, entre no laboratorio e tente achar sua familia.",
        "imagem": "acord2.png",
    },
    #inimigos ? no plural 
    #ele por acaso matou os bichos na mão ?
    {#15
        "texto": "No caminho do laboratório, acabou se deparando com uma planta. Quais são seus proximos passos?",
        "imagem": "cena.plant.png",
        "opcoes": [
            {"texto": "Enfretar", "prox": 16},
            {"texto": "Fugir", "prox": 17}
        ]
    },
    #Como ele foi parar fora do laboratorio
    {#16
        "texto": "Você foi comido pela planta.",
        "imagem": "img.louvinha2.png",
        "morte": True
    },
    {#17
        "texto": "Você abateu seus inimigos e por sorte encontra sua familia dentro do laboratorio. Parabens!" ,
        "imagem": "final1.png",
        "opcoes": [ 
            {"texto": "Avançar Menu", "prox": 0}
        ]        
    },
    
    #caso o usuario escolha porta ao inves da tubulação
    {#18
        "texto": "Você optou pela porta, mas logo na entrada se depara com um bisturi. Qual seria a melhor escolha?",
        "imagem": "es_arma.png",
        "opcoes": [
            {"texto": "Pegar", "prox": 19},
            {"texto": "Deixar", "prox": 19}
        ]
        
    },
    {#19
        "texto": "Logo em seguida, em sua frente tem um ser pronto para combate, na intenção de ataque. Qual escolha você deseja fazer?",
        "imagem": "verde.png",
        "opcoes": [
            {"texto": "lutar", "prox": 20},
            {"texto": "fugir", "prox": 20},
            {"texto": "stelf", "prox": 20}
            
        ]
    },
    {#20
        "texto": "Você morreu por um reptil verde!",
        "imagem": "floresta.png"
        
    }
]   


#Número zero no índice pois o Zero é a imagem inicial
indice=0

imagens=[]

def reiniciar():
    global indice
    indice = 0
    atualizar_cena()

#Função para alterar a cena
def proxima_cena():
    #chamou a variavel global indice 0 
    global indice
    #somou a variavel global indice para poder atualizar para proxima cena
    indice+=1
    #se indice for maior ou igual a len
    #len conta a quantidade de indice a partir do 1 
    if indice >=len(cenas):
        indice=0    
    atualizar_cena()
    
#Função para entrar no índice e mudar a cena de acordo com o índice
            #indice escolhido parametro que vai ser escolhido o indice
def ir_para(indice_escolhido):
    #chamo o indice global
    global indice
    #indice global igual(=) ao indice escolhido
    indice=indice_escolhido
    #função para atualizar a cena para o proximo indice
    atualizar_cena()
    
#Função para mudar a imagem da cena
def atualizar_cena():
    #cria uma variavel e armazena a lista cenas e o indice
    cena=cenas[indice]
    #função para mostrar as legendas // chama a variavel (cena, na qual armazena a lista e o indice) e chama o texto q absorve as legendas.
    mostrar_texto_em_partes(cena['texto'])
    #cria uma variavel "img" e chama o Photoimage. Dentro dos parametros adiciona (file= chama a variavel cena e aplica a imagem)
    img=PhotoImage(file=cena['imagem'])
    imagens.append(img)
    #chama a variavel fundo.label para reconhecer a imagem do indice inicial (0) e config
    fundo_label.config(image=img)
    
    
    #widget = componente || #winfo_children = função na qual analisa quais textos tem dentro da lista no botão
    for widget in botoes_frame.winfo_children():#Componente gráfico para interação do usuário
        widget.destroy()#remove o botão anterior para evitar duplicação
        
    #validação das opcoes(botoes)
    #se estiver alguma "opcoes" dentro da variavel cena:
    if "opcoes" in cena:
        #para opcoes na cena. Chama a lista de [opcoes]:
        for opcoes in cena["opcoes"]:
            #Variavel btn (Dentro dos parametros adiciona a janela na qual vai pertencer os botoes (botoes_frame), chama o texto opcoes e adiciona o texto 
            #q tem dentro das opcoes. Adiciona o comando, cria uma variavel "p" para armazenar o proximo indice [prox], e adiciona a função ir_para(p))
            btn=Button(botoes_frame, text=opcoes['texto'], command=lambda p=opcoes['prox']: ir_para(p))
            btn.pack(side=LEFT, padx=10, pady=10)
    elif "morte" in cena: 
        btn = Button(botoes_frame, text= "Reiniciar", command= reiniciar )
        btn.pack(side= LEFT, padx= 10, pady= 10)
    else:
        btn = Button(botoes_frame, text= "Avancar", command= proxima_cena)
        btn.pack(side= LEFT, padx= 10, pady= 10)
        

#Função para dividir o texto com os "||"
def mostrar_texto_em_partes(texto_completo):
    partes= texto_completo.split('||')
    def mostrar_parte(i):
        if i <len(partes):
            texto_var.set(partes[i])
            janela.after(3000,lambda:mostrar_parte(i+1))
    mostrar_parte(0)
    
#Código base do código para abrir a janela
janela = Tk()
#Tamanho da Janela
janela.geometry("600x500")
#Título da janela
janela.title("Codigo Verde")
#Configuração de alteração do tamanho da janela
janela.resizable(False, False)

img_inicial = PhotoImage(file=cenas[0]["imagem"])
fundo_label = Label(janela, image= img_inicial)
fundo_label.place(x=0, y=0)

texto_var = StringVar()
texto_var.set(cenas[0]["texto"])
texto_label = Label(janela, textvariable=texto_var, wraplength=580,
                    font=("Arial", 14), bg="black", fg="white",justify="center")
texto_label.place(x=0, y=390, width=600, height=50)
#Cor do botão
botoes_frame = Frame(janela, bg="#eeeeee")
#Posiciona
#Função essencial do código, Ele mantém a janela funcionandotob od otne
botoes_frame.place(x=10, y=440, width=580, height=50)

atualizar_cena()


janela.mainloop()
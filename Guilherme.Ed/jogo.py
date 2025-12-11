import random

class Jokenpo:
    def __init__(self):
        self.opcoes = ["pedra", "papel", "tesoura"]
        self.pontos_jogador = 0
        self.pontos_computador = 0

    def verificar_resultado(self, jogador, computador):
        if jogador == computador:
            return "Empate!"
        elif(
            (jogador == "pedra" and computador == "tesoura") or
            (jogador == "papel" and computador == "pedra") or
            (jogador == "tesoura" and computador == "papel") 
        ):
            self.pontos_jogador += 1
            return "voce venceu esta rodada!"
        else:
            self.pontos_computador += 1
            return "o computador venceu esta rodada!"

    def mostrar_placar(self):
        print(f"{self.pontos_jogador} X {self.pontos_computador}")    

    def jogar(self):
        print("JOKENPÔ\n")

        while self. pontos_jogador < 3 and self. pontos_computador < 3:
            print("Escolha:")
            print("PAPEL")
            print("PEDRA")
            print("TESOURA")
            jogador = input(">").lower().strip()

            if jogador not in self.opcoes:
                print("Escolha invalida. Tente novamente.\n")
                continue

            computador = random.choice(self.opcoes)
            print(f"O computador escolheu: {self.computador}")
            
            resultado = self.verificar_resultado(jogador, computador)
            print(resultado)
            self.mostrar_placar()
            print("-" * 30)

        if self.pontos_jogador ==3:
                print("parabens! voce venceu")
        else:
                print("O computador Venceu")
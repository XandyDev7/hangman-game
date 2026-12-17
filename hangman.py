from random import randint

def desenhar_gato(vidas):
    if vidas == 6:
        print("""
           /\_/\  
          ( o.o ) 
           > ^ <  
        """)
    elif vidas == 5:
        print("""
           /\_/\  
          ( o.o ) 
            > <  
        """)
    elif vidas == 4:
        print("""
           /\_/\  
          ( o.o ) 
        """)
    elif vidas == 3:
        print("""
          ( o.o )
        """)
    elif vidas == 2:
        print("""
            \___/
        """)
    elif vidas == 1:
        print("""
             .
        """)
    elif vidas == 0:
        print("""
             (o gato desapareceu...)
        """)

segredo = ["SEIYA", "SHIRYU", "HYOGA", "SHUN", "IKKI", "SAORI"]

tam_lista = len(segredo)
pos = randint(0, tam_lista - 1)
palavra = segredo[pos]

# 4. Cria a lista de tracinhos 
tracinhos = []
for i in range(len(palavra)):
    tracinhos.append("_")

vidas = 6
letras_usadas = []

ganhou = False
perdeu = False

print("==========================================================")
print("JOGO DA FORCA: CAVALEIROS DO ZODÍACO!  🛡️")
print("==========================================================")
print("Adivinha o cavaleiro antes que o gato suma.")

while not ganhou and not perdeu:
    print("\n--------------------------------------------------")
    # Desenha o estado atual do gato
    desenhar_gato(vidas)
    
    print("Vidas restantes:", vidas)
    print("Letras já usadas:", letras_usadas)
    
    print("Palavra: ", end="")
    for letra in tracinhos:
        print(letra, end=" ")
    print()  # Pula a linha
    
    chute = input("Digite uma letra: ").upper()
    
    if chute in letras_usadas:
        print("Você já tentou essa letra antes! Tente outra (não perde vida).")
        
        
    # Guarda a letra tentada
    letras_usadas.append(chute)
    
    # Verifica se a letra existe na palavra secreta
    acertou_letra = False
    for i in range(len(palavra)):
        if palavra[i] == chute:
            tracinhos[i] = chute
            acertou_letra = True
            
    if acertou_letra:
        print("  faz parte do nome do Cavaleiro.")
    else:
        print("Essa letra não está no nome.")
        vidas = vidas - 1
        
    tem_traco = False
    for letra in tracinhos:
        if letra == "_":
            tem_traco = True
            
    if tem_traco == False:
        ganhou = True
        
    # Verifica se esgotou as vidas
    if vidas == 0:
        perdeu = True

print("\n==================================================")
desenhar_gato(vidas)

if ganhou:
    print("O cavaleiro era:", palavra)
else:
    print("Você perdeu,a palavra era:", palavra)

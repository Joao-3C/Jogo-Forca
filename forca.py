import time
import random
import os

palavras = ["banana" , "abacaxi", "laranja", "melancia", "uva", "morango", "kiwi", "manga", "caju", "tangerina", "macaco", "elefante", "girafa", "zebra", "leao", "tigre", "cachorro", "gato", "coelho", "hamster", "jogar", "programar", "computador", "teclado", "mouse", "monitor", "internet", "python", "java", "javascript", "html", "css", "linux", "windows", "macos", "android", "iphone", "tablet", "notebook", "livro", "revista", "jornal", "caneta", "lapis", "borracha", "ruler", "mesa", "cadeira", "sofa", "correr", "pular", "nadar", "voar", "dormir", "comer", "beber", "falar", "ouvir", "ver", "andar", "trabalhar", "estudar", "ensinar", "aprender" ]
palavra_aleatoria = random.choice(palavras)
palavra_secreta = "_" * len(palavra_aleatoria)
letras_escolhidas = []
vidas = 6
opcoes_boneco = {
    6: """
|------
|     
|   
|    
|
""",
    5: """
|------
|     o 
|   
|    
|
""",
    4: """
|------
|     o 
|     |
|    
|
""",
    3: """
|------
|     o 
|    /|
|    
|
""",
    2: """
|------
|     o 
|    /|\\
|    
|
""",
    1: """
|------
|     o 
|    /|\\
|    / 
|
""",
    0: """
|------
|     o 
|    /|\\
|    / \\
|
   FIM DO JOGO
"""
}

while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Letras já escolhidas: ", " ".join(letras_escolhidas))
    print(opcoes_boneco[vidas])
    print(palavra_secreta)
    
    input_letra = input("Escolha uma letra: ").lower()
    if len(input_letra) != 1 or not input_letra.isalpha():
        print("Por favor, escolha apenas uma letra.")
        time.sleep(3)
        continue
    letras_escolhidas.append(input_letra)

    if input_letra in palavra_aleatoria:        
        for i in range(len(palavra_aleatoria)):
            if palavra_aleatoria[i] == input_letra:
                palavra_secreta = palavra_secreta[:i] + input_letra + palavra_secreta[i+1:]
    else:
        vidas -= 1
        if vidas == 0:
            os.system('cls' if os.name == 'nt' else 'clear')
            print(opcoes_boneco[vidas])
            print(f"A palavra era: {palavra_aleatoria}")
            break
    
    if palavra_secreta == palavra_aleatoria:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Parabéns! Você ganhou! A palavra era:", palavra_aleatoria)
        print("Letras escolhidas: ", " ".join(letras_escolhidas))
        print(opcoes_boneco[vidas])
        print(palavra_secreta)
        break
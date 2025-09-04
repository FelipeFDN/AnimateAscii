from functions import *

#Quantas vezes a animação é executada - pensar numa melhor forma de executar até que o user não queira
runs = 10

opt = 0
while 1:
    if(opt != 1):
        string = input("Informe o texto: ")
        string = string.upper()
        sprite = combineSprites(string, " ")

    for i in range(runs):
        animationVHS(sprite) #Animação fixa, mas poderia ter uma função de seleção de animação...

    opt = int(input("\nO que deseja?\n(1) Repetir\n(2) Novo texto\n(3) Sair\n"))
    if(opt not in (1,2)):
        break
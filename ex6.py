def classificar_velocidade():
    velocidade = int(input("Digite a velocidade: "))
    if velocidade == 0 or velocidade <= 40:
        print ("Lento")
    
    elif velocidade == 41 or velocidade <= 80:
        print ("Normal")
    
    elif velocidade == 81 or velocidade <= 120:
        print ("Rápido")
    
    elif velocidade > 120:
        print ("Muito Rápido")
    
    



classificar_velocidade ()
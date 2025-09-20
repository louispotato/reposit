#almoco = ("feijoada" , "strogonoff", "peixe","carne")
#escolha = int(input("digite uma opcao de 0 a 3 :"))
#print(almoco[escolha])

#grupos = ("Blackpink", "STRAY KIDS","ATEEZ","Twice")
#for c in grupos :
   # print(c)
    #print("terminou")

#for i in range(0, len(almoco)):
   # print(f'o comida na posicao {i} é : {almoco[i]}')


def comparaDoisNumeros(num1,num2):
    if num1 > num2 :
        print ("o primeiro numero é maior ")
    elif num2 > num1 :
        print("o segundo numero é maior")
    else :
        print("os numeros são iguais")
        print (comparaDoisNumeros(5,10))
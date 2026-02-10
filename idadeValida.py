while True:
    try:
        idade = int(input("Informe sua idade: "))
        if idade <=0:
            print("A idade deve ser maior que zero!")
            print(" Não deve ter letras!")
            print("Não deve ter zero!")
            print("Não dee ter numeros negativos!")
        else:
            break
    except ValueError:
        print("somente numeros.")

print("idade solicitada: ", idade)        
        
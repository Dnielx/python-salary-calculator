def calculo(valor1,valor2,valor3):
    return (valor1 + valor2) * valor3
    
def contas(salario):
    if salario>=5000:
        return f"vocé ganha bem: {salario}"
    
    elif salario>=3500: 
         return f"vocé ganha medio:{salario}"
    
    else :
         return f"voce ganha menos: {salario}"

def main():
    print("Calculadora de Salario imaginaveis")
    
    valor1 = float(input("digite seu primeiro salario:"))
    valor2 = float(input("digite seu segundo salario:" ))
    valor3 = float(input("digite seu terceiro salario:"))
    
    salario = calculo(valor1,valor2,valor3)
    resultado = contas(salario)
    
    print(f"resultado : {resultado}")
    
    
main()

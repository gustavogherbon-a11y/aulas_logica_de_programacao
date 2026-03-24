salario = float(input("Informe seu salário: "))
reajuste = float(input("Percentual de reajuste: "))
novo_salario = salario * (1 + (reajuste/100))
print("Novo salário: ", novo_salario)
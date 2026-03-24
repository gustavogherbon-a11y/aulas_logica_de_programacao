#Obtenção de dados
dias = int(input("Insira a quantidade de dias: "))
horas = int(input("Insira a quantidade de horas: "))
minutos =int(input("Insira a quantidade de minutos"))
segundos = int(input("Insira a quantidade de segundos"))


dia = dias * 24 * 60 * 60 #Dia em segundos
hora = hora * 60 * 60     #horas em segundos
minutos = minutos * 60    #minutos em segundos

#somando tudo
total = dia + hora + minutos + segundos

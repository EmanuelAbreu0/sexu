expressao=input("escreva uma expressao matematica ... ")

if "+" in expressao:
    caracteres=expressao.split("+") # .split ele vai o resultado
    n1=caracteres[0] # as listas sempre começam com 0, os conchetes podem ter o nome de posição.
    n1=int(n1)
    n2=caracteres[1] 
    n2=int(n2)
    resultado=n1+n2
if "-" in expressao:
    caracteres=expressao.split("-")
    n1=caracteres[0]
    n1=int(n1)
    n2=caracteres[1]
    n2=int(n2)
    resultado=n1-n2
if "/" in expressao:
    caracteres=expressao.split("/")
    n1=caracteres[0]
    n1=int(n1)
    n2=caracteres[1]
    n2=int(n2)
    resultado=n1/n2
if "*" in expressao:
    caracteres=expressao.split("*")
    n1=caracteres[0]
    n1=int(n1)
    n2=caracteres[1]
    n2=int(n2)
    resultado=n1*n2

print(resultado)
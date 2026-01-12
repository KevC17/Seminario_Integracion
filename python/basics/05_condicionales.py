"""
Pide salario y desempeño(1-5)
si el desempeño es:
>4 = 15%
>3 = 10%
>2 = 5%
>1 = 2%
"""

salario = int(input("Ingrese el salario: "))
desempeño = int(input("Ingrese el desempeño: "))

if desempeño == 5:
    print("Su salario es: ",salario*1.15)
elif desempeño == 4:
    print("Su salario es: ",salario*1.1)
elif desempeño == 3:
    print("Su salario es: ",salario*1.05)
elif desempeño == 2:
    print("Su salario es: ",salario*1.02)
else:
    print("Su salario es: ",salario)
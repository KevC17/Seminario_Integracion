"""
Pide el salario y clasifica el cargo
<1000 junior
1000-2000 semi senio
>2000 senior
"""
salario = int(input("Ingrese el salario"))

if salario > 2000:
    print("Senior")
elif salario < 1000:
    print("Junior")
else:
    print("Semi senior")
"""
**-Entrada de usuario
**-operaciones aritmeticas basicas

"""
#Small project "SIMPLE CALCULATOR"

#STEP 1 GET USER  INPUT FOR TWO NUMBERS

num1 = float(input("Ingrese un numero: "))
num2 = float(input("Ingrese otro numero: "))

#STEP 2 PERFORM ARITMETIC OPERATION

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2
exponent = num1 ** num2
modulo = num1 % num2

#STEP 3 DISPLAY THE RESULT
print("\n---- Calculadora ----")
print(f'addition:{num1} + {num2}= {addition}')
print(f'subtraction:{num1} - {num2}= {subtraction}')
print(f'multiplication:{num1} * {num2}= {multiplication}')
print(f'division:{num1} / {num2}= {division}')
print(f'exponent:{num1} ** {num2}= {exponent}')
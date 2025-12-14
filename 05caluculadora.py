class OperadorInvalido(Exception):
    pass

def calcular(expresion):
    try:
        num1, op, num2 = expresion.split()
        num1 = float(num1)
        num2 = float(num2)

        if op == "+":
            return num1 + num2
        elif op == "-":
            return num1 - num2
        elif op == "*":
            return num1 * num2
        elif op == "/":
            if num2 == 0:
                raise ZeroDivisionError
            return num1 / num2
        else:
            raise OperadorInvalido("Operador no válido")

    except ZeroDivisionError:
        print("Error: división entre cero")
    except ValueError:
        print("Error: valores inválidos")
    except OperadorInvalido as e:
        print(e)

print(calcular("10 / 2"))
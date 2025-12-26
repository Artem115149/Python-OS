def main():
    while True:
        print("Добропожаловать в калькулятор!")
        d = str(input("Ведите матиматическое действие: "))
        a = int(input("Ведите первое число: "))
        b = int(input("Ведите второе число: "))
        if d == "+":
            print(a + b)
        elif d == "-":
            print(a - b)
        elif d == "*":
            print(a * b)
        elif d == "/":
            print(a / b)
        else:
            print("Неизвестное действие!")
        print("Вы хотите продолжить?")
        print("1)Да")
        print("2)Нет")
        c = int(input())
        if c == 2:
            break
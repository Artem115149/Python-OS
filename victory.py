def main():
    popitki = 3
    from random import randint as rd
    while True:
        if popitki == 0:
            break
        print("Добропожаловать в матиматическую викторину!")
        print("Ваша задача вести правильный ответ. У вас 3 попытки")
        while True:
            if popitki == 0:
                break
            a = rd(1, 50)
            b = rd(1, 50)
            print(f"Вопрос: {a}+{b}")
            while True:
                if a + b == int(input()):
                    break
                else:
                    popitki -= 1
                    if popitki == 0:
                        break
                    print(f"У вас осталось {popitki} попыток!")
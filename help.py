def main():
    while True:
        print("Выберите чем вам помочь:")
        print("1) Команды")
        print("2) Помощь разроботчикам")
        print("3) Мне ненужна помощь")
        if 1 == int(input()):
            print("Команды:")
            print("quit или exit - Выход")
            print("calc - Калькулятор")
            print("victory - Математическая викторина")
        if 2 == int(input()):
            print("Все очень просто в вашей программе должна быть функция main. \n Дальше в ваша программа должна быть прописанна в PRGlist.txt \n И все!")
        if 3 == int(input()):
            print("Досвидание!")
            break
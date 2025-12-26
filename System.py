from programmeneger import importpr as PRGMN
import importlib
print("Запуск системы...")
print("Идёт запуск PRGMN")
program_names = PRGMN()
print(f"Обнаруженные программы - {program_names}")

modules = []

for name in program_names:
    module = importlib.import_module(name)
    modules.append(module)

print("Модуль программ успешно запущен!")

print("Идёт получение данных...")
with open("Sysdll.dll", "r") as file:
    name = file.readline().strip()
    password = file.readline().strip()

print(f'Рады вас снова видеть {name}')
print("Для продолжения введите пароль:")

popitki = 10

while True:
    urps = input()
    if urps == password:
        print("Добропожаловать!")
        break
    else:
        if popitki == 0:
            exit()
        popitki -= 1
        print(f"Пороль не верный! У вас осталось {popitki} попыток!")

while True:
    print("|Python OS 1.0")
    cmd = input("|-----> ").strip()
    if cmd.lower() in ["exit", "quit"]:
        exit()
    if cmd in program_names:
        index = program_names.index(cmd)
        modules[index].main()
    else:
        print("Неизвестная команда!")
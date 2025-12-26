def oobe():
    print("Доброжаловать в первоначальную настройку!")
    print("Ведите имя для последущего входа:")
    Name = str(input())
    print("Ведите пороль для последущего входа:")
    Pass = str(input())

    with open("Sysdll.dll", "w") as file:
        file.write(Name + " \n")
        file.write(Pass)
oobe()
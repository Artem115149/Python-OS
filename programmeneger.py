def importpr():
    with open("PRGlist.txt", "r") as file:
        PRGln = file.readlines()
        PRG = ["0"]*len(PRGln)
        for i in range(len(PRGln)):
            PRG[i] = PRGln[i].strip("\n")
        return PRG
importpr()
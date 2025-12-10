#créattion du dictionaire de totaux

tot = {}

with open("data", "r") as f:
    opened = True
    isName = True
    name = ""
    cal = 0
    for ligne in f:

        if isName == True:
            name = ligne
            isName = False
        else:
            if ligne == "\n":
                isName = True
                tot[name] = cal
                cal = 0
            else:
                cal += int(ligne)

maxName1 = ""
maxCal1 = 0
for key, value in tot.items():
    if value > maxCal1:
        maxCal1 = value
        maxName1 = key
tot.pop(maxName1, None)

maxName2 = ""
maxCal2 = 0
for key, value in tot.items():
    if value > maxCal2:
        maxCal2 = value
        maxName2 = key
tot.pop(maxName2, None)

maxName3 = ""
maxCal3 = 0
for key, value in tot.items():
    if value > maxCal3:
        maxCal3 = value
        maxName3 = key
tot.pop(maxName3, None)

def start():
    print("🍪 Elf of the day : ", maxName1, "with ", maxCal1, "calories !")
    print("🥈 Then comes ", maxName2, "(", maxCal2, ") and ", maxName3, "(", maxCal3, ")")
    print("🎁 Combined snack power of the top 3: ", maxCal1+maxCal2+maxCal3, " calories!")
    
    

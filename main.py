import os

end: bool = False

def screen():
    verPos = range(23)
    horPos = range(62)
    for posX in verPos:
        if posX == 0 or posX == 22:
            print("#"*62)
        else:
           print('#'+' '*60+'#')

def userPosOnScr(x: int, y: int):
    yRows = range(23)
    xRows = range(62)
    emptyPostions = ' '*60
    userPos = ' '*60
    posList = []
    userPostion=x+1
    
    for rowY in yRows:
        if rowY == 0 or rowY == 22:
            print("#"*62)
        else:
            if rowY+1 == y:
                # putting user char to proper positon implementation
                for column in range(len(userPos)):
                    if column+1 != x:
                        posList.append(' ')
                    else:
                        posList.append('@')
                    

                step1 = str(userPosList)
                clean = step1.strip("[']")
                print('#'+clean+'#')
            else:    
                print('#'+emptyPostions+'#')
            


def nav(direction: str, curentPos):

    if direction == "d":
        curentPos['xPos'] = curentPos["xPos"]+1
    elif direction =="a":
        if curentPos["xPos"] == 0:
            print('You hitted the wall')
            return 0
        else:
            curentPos["xPos"] = curentPos["xPos"]-1
    elif direction == "w":
        if curentPos["yPos"]==0:
            print('You hitted the wall')
            return 0
        else:
            curentPos["yPos"]=curentPos["yPos"]-1
    elif direction == "s":
        curentPos["yPos"] = curentPos['yPos']+1
    elif direction == "q":
        return "stop"
    else:
        print("No such direction")

    return curentPos

def printPos(pos):
    os.system("clear")
    print("---"*10)
    yLast = pos["yPos"] - 1
    if pos["yPos"] == 0:
        if pos["xPos"] != 0:
            print(" "*pos["xPos"]+"@")
        else:
            print("@")
    else:
        for i in range(pos["yPos"]):
            if i == yLast:
                print(" "*pos["xPos"]+"@")
            else:
                print("")

    print("---"*10)


def main():
    playerPos ={"xPos":1, "yPos":1}
    print(" "*10+"hello user, enter position. Use key for moving 'w', 's', 'a', 'd'"+ "\n Your character is '@'")
    while end == False:
        direction = input("where do you want to go): ").lower()
        newPos = nav(direction, playerPos)
        if newPos == 0:
            print("Game Over :(")
            break
        elif newPos == "stop":
            os.system("clear")
            print("Game Stoped")
            break
        else:
            # printPos(newPos)
            userPosOnScr(newPos["xPos"], newPos["yPos"])

    
 

if __name__ == "__main__":
    main()
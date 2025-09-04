import os
import time
from sprites import sprite_dict

def combineSprites(str, space="   "):
    chars = list(str)
    finalSprite = []
    for char in chars:
        search = sprite_dict.get(char, sprite_dict.get(" "))
        finalSprite.append(search.sprite)

    ret = []
    for lines in zip(*finalSprite):
        ret.append(space.join(lines))

    return ret

def animationVHS(sprite, speed=0.1):
    for i in range(len(sprite)):
        os.system("cls" if os.name == "nt" else "clear")

        line = 0
        
        for lines in sprite:
            x = 0
            if(line == (i%len(sprite))):
                x = 2
            print(" " * x  + lines)
            line+=1

        time.sleep(speed)
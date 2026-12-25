import os
import shutil

key = str(input("Gib den Schlüssel ein: "))

if key == "BjI52317uN&u*^Xn*pb8*NRC#3&XR0I@a3F5*4":
    print("das ist ein escape room für linux und für spaß mach was du willst und hab spaß:)")
    print("Richtig! Du hast das Level abgeschlossen.")
    print("was du für level 2 brauchst cd cat ls -la")

    if os.path.exists("key.txt"):
        if os.path.exists("level2"):
            shutil.rmtree("level2")
            os.remove("level2/key.txt")
else:
    print("Falsch! Versuche es erneut.")


# Hier ist der Code und der Schlüssel für das Next Level!



































































































if not os.path.exists("level3"):
    os.makedirs(".level3")
    with open(".level3/key.txt", "w") as f:
        f.write("8!&$454#e54wJulmr$8g#1#1DHx9!902EG&g0C%Yä")
import os

shut=input("do you want to shud down your computer?")

if shut=="no":
    exit()
else:
    os.system("shutdown /s /t 1")

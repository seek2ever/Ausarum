import os


for root, dirs, files in os.walk("C:\\Users\\Wang\\Desktop"):
    for file in files:
        print(f"{root}\\{file}")

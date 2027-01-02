# file handling

with open("notes.txt", "w") as file:
    file.write("python\n")
    file.write("HTML\n")


try:
    with open("narks.txt", ) as file:
        print(file.read)
except FileNotFoundError:
    print("No saved file yet")

with open("marks.txt", "a") as file:
    file.write("sarah,65,70,55\n")

with open("notes.txt", "w" ) as file:
    file.write("owen\n")

with open("notes.txt", "a") as file:
    file.write("BITC\n")

with open("notes.txt", "r" ) as file:
    for line in file:
        print(line.strip())


    



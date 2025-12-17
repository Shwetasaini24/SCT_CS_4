
print("Keystroke Logger Started")
print("Type 'exit' to stop logging\n")

with open("keystrokes.txt", "w") as file:
    while True:
        data = input(">> ")
        if data.lower() == "exit":
            break
        file.write(data + "\n")

print("Keystrokes saved to keystrokes.txt")

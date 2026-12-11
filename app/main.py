import sys


def main():
    builtins = ["exit","echo","type"]
    while True:
        sys.stdout.write("$ ")
        command = input()
        if command in builtins:
            if command == "exit":
                break
        elif command[0:4] == "echo":
            print(command[5:])
        elif command.startswith("type"):
            type_command = command[5:]
            if type_command in builtins:
                print(f"{type_command}: is a shell builtin")
            else:
                print(f"{type_command}: not found")

        else:
            print(f"{command}: command not found")
            pass


if __name__ == "__main__":
    main()

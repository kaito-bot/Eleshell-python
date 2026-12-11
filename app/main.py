import sys


def main():
    builtins = ["exit","echo"]
    while True:
        sys.stdout.write("$ ")
        command = input()
        if command in builtins:
            if command == "exit":
                break
        elif command[0:4] == "echo":
            print(command[5:])

        else:
            print(f"{command}: command not found")
            pass


if __name__ == "__main__":
    main()

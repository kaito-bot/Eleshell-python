import sys


def main():
    builtins = ["exit"]
    while True:
        sys.stdout.write("$ ")
        command = input()
        if command in builtins:
            if command == "exit":
                return
        print(f"{command}: command not found")
        pass


if __name__ == "__main__":
    main()

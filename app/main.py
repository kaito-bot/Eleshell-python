import sys
import os
from pathlib import Path

def path_exists(subcommand):
    paths = os.environ.get("PATH").split(os.pathsep)
    for path in paths:
        full_path = os.path.join(path,subcommand)
        if os.path.isfile(full_path) and  os.access(full_path, os.X_OK):
            print(f"{subcommand} is {full_path}")
            return
    print(f"{subcommand}: not found")

def builtin_or_executable(command):
    subcommand = command[5:]
    builtins = ["exit","echo","type"]
    if subcommand in builtins:
        print(f"{subcommand} is a shell builtin")
    else:
        path_exists(subcommand)


def main():
    while True:
        sys.stdout.write("$ ")
        command = input()
        if command in builtins:
            if command == "exit":
                break
        elif command[0:4] == "echo":
            print(command[5:])
        elif command.startswith("type"):
             builtin_or_executable(command)
        else:
            print(f"{command}: command not found")
            pass


if __name__ == "__main__":
    main()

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
            subcommand = command[5:]
            if subcommand in builtins:
                print(f"{subcommand} is a shell builtin")
            

            else:
                # # extract the paths from rnv variabe first
                # paths = os.environ.get("PATH").split(os.pathsep)
                # # print("paths",paths)
                # flag = 0
                # for path in paths:
                #    if not os.path.exists(path):
                #        continue
                #    dirs = os.listdir(path)
                #    if dirs:
                
                #     # print("dirs",dirs,"in",path)
                #     for dir in dirs:

                #         file_path = os.path.join(path,dir)
                #         #    print(file_path)
                #         if (os.path.splitext(dir)[0] == type_command) and (os.path.isfile(file_path)) and  os.access(file_path, os.X_OK):
                #             flag = 1
                #             print(f"{type_command} is {file_path}")
                    

                # if flag==0:
                #     print(f"{type_command}: not found")
                path_exists(subcommand)


        else:
            print(f"{command}: command not found")
            pass


if __name__ == "__main__":
    main()

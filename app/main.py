import sys
import os
from pathlib import Path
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
                print(f"{type_command} is a shell builtin")
            

            else:
                # extract the paths from rnv variabe first
                paths = os.environ.get("PATH").split(os.pathsep)
                print("paths",paths)
                flag = 0
                for path in paths:
                   if not os.path.exists(path):
                       continue
                   dirs = os.listdir(path)
                   if dirs:
                
                    print("dirs",dirs,"in",path)
                    for dir in dirs:

                        file_path = os.path.join(path,dir)
                        #    print(file_path)
                        if (os.path.splitext(dir)[0] == type_command) and (os.path.isfile(file_path)) and  os.access(file_path, os.X_OK):
                            flag = 1
                            print(file_path)
                    
                   else:
                        print("else:",dirs)
                        if (os.path.isfile(dirs)):
                            print("program is reching here")

                if flag==0:
                    print(f"{type_command}: not found")

        else:
            print(f"{command}: command not found")
            pass


if __name__ == "__main__":
    main()

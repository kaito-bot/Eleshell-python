import sys
import os
import subprocess
builtins = ["exit","echo","type"]
def find_executable(subcommand):
    paths = os.environ.get("PATH").split(os.pathsep)
    for path in paths:
        full_path = os.path.join(path,subcommand)
        if os.path.isfile(full_path) and  os.access(full_path, os.X_OK):
            
            return full_path
    return None

def handle_type(command):
    subcommand = command
    if subcommand in builtins:
        print(f"{subcommand} is a shell builtin")
    else:
        full_path = find_executable(subcommand)
        if full_path:
            print(f"{subcommand} is {full_path}")
        else:
            print(f"{subcommand}: not found")


def main():
    while True:
        sys.stdout.write("$ ")
        inp = input()
        command = inp.split(maxsplit=1)
        cmd=""
        subcmd=""
        cmdlen = len(command)
        if cmdlen==0:
            continue
        if cmdlen==1:
             cmd = command[0]
        else:
            cmd = command[0]
            subcmd = command[1].strip()
        if cmd == "exit":
            break
        elif cmd == "echo":
            if cmdlen==1:
                continue
            else:
                print(subcmd)
        elif cmd =="type":
             if len(command)==2:
                handle_type(subcmd)
             else:
                 continue
        else:
            # check if the command is executable by calling the find_executable()
            full_path = find_executable(cmd)
            if full_path:
                # find a way to execute that executable on that path , and also pass the args that are present in subcmd
                # print("command looks like this:",command)
                res = subprocess.run(inp.split(),capture_output=True,text=True)
                print(res.stdout.strip())

            else:
                print(f"{cmd}: command not found")



if __name__ == "__main__":
    main()

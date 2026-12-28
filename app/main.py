import sys
import os
import subprocess
builtins = ["exit","echo","type","pwd"]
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

def handle_echo(command):
    parsestr=""
    if command[0]=="'":
        parsestr = command.split("'")
        echostr=""
        for str in parsestr:
            echostr+=str
        print(echostr)
    else:
        echostr = " ".join(command.split())
        print(echostr)



def find_path(abspath):
    if os.path.isfile(abspath) or os.path.isdir(abspath):
        return True
    return False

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
                handle_echo(subcmd)
        elif cmd =="type":
             if len(command)==2:
                handle_type(subcmd)
             else:
                 continue
        elif cmd == "pwd":
            cur_dir = os.getcwd()
            print(cur_dir)

        elif cmd=="cd":
            if subcmd == "~":
                homepath = os.environ.get("HOME")
                os.chdir(homepath)
                continue
            exists = find_path(subcmd)
            if exists:
                os.chdir(subcmd)

            else:
                print(f"cd: {subcmd}: No such file or directory")

        else:
            # check if the command is executable by calling the find_executable()
            full_path = find_executable(cmd)
            if full_path:
                if subcmd[0]=="'":
                    subcmdlst =subcmd.split("'")
                    subcmdlst.insert(0,cmd)
                    itemlst=[]
                    for item in subcmdlst :
                        if item==" " or item=="":
                            continue
                        else:
                            itemlst.append(item)
                    # print("itemlst",itemlst)
                    subprocess.run(itemlst)
                else:
                    subprocess.run(inp.split())
            else:
                print(f"{cmd}: command not found")



if __name__ == "__main__":
    main()

#!/usr/bin/env python3
import sys
import subprocess


def checkarg(argn: int):
    if len(sys.argv) > argn:
        return sys.argv[argn]
    return None


HelpMessage = """
defcom <options>

This program encapsulates the major sub-commands of the DEFCOM.
It purely exists because people kept mis-typing the command line arguments of the base functions.

So I gave in to popular demand......

Valid inputs are:
    defcom build node <name>
    defcom build <name>
    defcom build all

    defcom clean node <name>
    defcom clean <name>
    defcom clean all

    defcom launch
    defcom launch <file>

    defcom dump <type> <file>

    defcom new <type> <name>
    defcom new node <type> <name>

    defcom new launcher 
"""

if __name__  == '__main__':

    # Check the input against known mis-types (sigh.... the user can't be trusted to read)
    # Handle all combinations of the build function
    if checkarg(1) == 'build':
        if checkarg(2) == 'node':
            subprocess.run(["defcombuild","node"] + sys.argv[3:])
        elif checkarg(2) == 'all':
            subprocess.run(["defcombuild",'all'] + sys.argv[3:]) 
        else:
            subprocess.run(["defcombuild","node"] + sys.argv[2:])

    # All combinations of the clean function
    elif checkarg(1) == 'clean':
        if checkarg(2) == 'node':
            subprocess.run(["defcombuild","clean"] + sys.argv[3:])
        elif checkarg(2) == 'all':
            subprocess.run(["defcombuild",'cleanall'] + sys.argv[3:]) 
        else:
            subprocess.run(["defcombuild","clean"] + sys.argv[2:])

    # Launch Command
    elif checkarg(1) == 'launch':
        subprocess.run(["defcomlaunch"] + sys.argv[2:])

    # Dump command
    elif  checkarg(1) == 'dump':
        subprocess.run(["defcomdump"] + sys.argv[2:])

    # Creation Command
    elif checkarg(1) == 'new':
        if checkarg(2) == 'node':
            subprocess.run(["defcomtool","newnode"] + sys.argv[3:])
        elif checkarg(2) == 'launcher':
            subprocess.run(["defcomtool","newlauncher"] + sys.argv[3:])
        else:
            subprocess.run(["defcomtool","newnode"] + sys.argv[2:])

    elif (checkarg(1) == 'help') or (checkarg(1) == '?') or (checkarg(1) == '--help'):
        print(HelpMessage)

    #else
    else:
        print("\tDEFCOM: Please be a little more specific!")


#!/bin/sh
if [[ $EUID -ne 0 ]]; then
    echo "This script must be run with sudo or as root."
    exit 1
fi

#copy the libraries
mkdir /opt/DEFCOM
cp -rv CPPLib PythonLib tools /opt/DEFCOM

# add the executables
cp -v tools/installed/* /opt/homebrew/bin
chmod +x /opt/homebrew/bin/defcomtool
chmod +x /opt/homebrew/bin/defcombuild
chmod +x /opt/homebrew/bin/defcomlaunch
chmod +x /opt/homebrew/bin/defcomdump

# Init the pyenv for nodes
cd /opt/DEFCOM/tools/
defcombuild clean defcomdump
defcombuild node defcomdump

echo "Installed DEFCOM!"

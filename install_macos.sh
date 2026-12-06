#!/bin/sh
if [[ $EUID -ne 0 ]]; then
    echo "This script must be run with sudo or as root."
    exit 1
fi

#copy the libraries
mkdir /opt/DEFCOM
cp -rv CPPLib PythonLib tools /opt/DEFCOM

# add the executables
cp -v tools/installed/* /usr/local/bin
chmod +x /usr/local/bin/defcomtool
chmod +x /usr/local/bin/defcombuild
chmod +x /usr/local/bin/defcomlaunch
chmod +x /usr/local/bin/defcomdump
chmod +x /usr/local/bin/defcom

# Init the pyenv for nodes
cd /opt/DEFCOM/tools/
defcombuild clean defcomdump
defcombuild node defcomdump

echo "Installed DEFCOM!"

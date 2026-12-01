#!/bin/bash

if [ "$EUID" -ne 0 ]; then
    echo "This script must be run with sudo or as root."
    exit 1
fi

mkdir -p /opt/DEFCOM

cp -Rv CPPLib PythonLib tools /opt/DEFCOM/

install -m 755 tools/installed/defcomtool   /usr/local/bin/
install -m 755 tools/installed/defcombuild  /usr/local/bin/
install -m 755 tools/installed/defcomlaunch /usr/local/bin/
install -m 755 tools/installed/defcomdump   /usr/local/bin/

cd /opt/DEFCOM/tools || exit 1

defcombuild clean defcomdump
defcombuild node defcomdump

echo "Installed DEFCOM!"

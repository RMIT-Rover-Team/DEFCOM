# DEFCOM Tools Reference

## Overview

DEFCOM provides a complete toolchain for managing robotics projects with multiple nodes, including creation, building, launching, and debugging capabilities.

## Tool Descriptions

### defcomtool

**Purpose**: Creates new nodes and generates launch files for projects.

**Usage**:
```bash
# Create a new C++ node
defcomtool newnode cpp MyNodeName

# Create a new Python node  
defcomtool newnode py MyNodeName

# Create a new launch file
defcomtool newlauncher
```

### defcombuild

**Purpose**: Handles building individual nodes or all nodes within a project directory, including environment cleaning.

**Usage**:
```bash
# Build a specific node
defcombuild node MyNodeName

# Build all nodes in project
defcombuild all

# Clean build environment for specific node
defcombuild clean MyNodeName

# Clean build environment for all nodes
defcombuild cleanall
```

### defcomlaunch

**Purpose**: Launches nodes according to specifications in a launch.defcom file, forwarding output to a central terminal with node-specific prefixes.

**Usage**:
```bash
# Launch all nodes in current directory
defcomlaunch
```

### defcomdump

**Purpose**: A packet tracer and generator for debugging and testing DEFCOM nodes.

**Usage**:
```bash
# Run packet tracer
defcomdump
```

## Template Files

The tools directory contains template files for creating new components:

- **template.cmake**: CMake template for C++ projects
- **template.cpp**: C++ source template
- **template.py**: Python source template  
- **template.defcom**: DEFCOM file template
- **pystarttemplate.sh**: Python startup script template

## Project Structure Requirements

Tools expect the following project structure:
```
Project Folder/
├── Node1/
│   ├── COMFILES/
│   ├── src/
│   └── CMakeLists.txt (for C++)
├── Node2/
│   ├── COMFILES/
│   ├── src/
│   └── CMakeLists.txt (for C++)
└── launch.defcom
```

## Launch File Format

The launch.defcom file defines how nodes should be launched:

```
Nodes {
    Node1 {
        Order: 0
        PostDelay: 0.1
        Args: []
    }
    Node2 {
        Order: 1
        PostDelay: 0.1
        Args: [-test,1]
    }
}

Environment {
    MyHostname: localhost
    SomeOtherEnv: 123
}
```

## Example Workflow

1. **Create project structure**:
```bash
defcomtool newnode cpp PublisherNode
defcomtool newnode cpp SubscriberNode
defcomtool newlauncher
```

2. **Build project**:
```bash
defcombuild all
```

3. **Launch project**:
```bash
defcomlaunch
```

## Common Issues and Solutions

### Permission Issues
- All tools require appropriate permissions to access network resources
- Run with `sudo` when needed for network operations

### Network Configuration
- Ensure FQDN resolves properly or use IP addresses
- Verify multicast settings if using Lossy channels
- Check `/etc/hosts` entries for node resolution

### Build Problems
- Ensure all required dependencies are installed
- Verify CMakeLists.txt for C++ projects
- Check Python virtual environments for Python projects

## Debugging with defcomdump

The defcomdump tool can trace packet flows:
- Generate test packets
- Monitor communication between nodes
- Debug connectivity issues
- Verify message format correctness
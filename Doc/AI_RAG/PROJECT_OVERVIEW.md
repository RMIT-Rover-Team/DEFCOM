# DEFCOM Project Overview

## Project Summary

DEFCOM (Defined Communications) is a lightweight communication framework designed to replace ROS/ROS2 in robotics deployments. It provides seamless interaction between nodes using various communication patterns including Publisher/Subscriber, Lossy Multicast, and Transactional (Request/Response) channels.

## Key Features

- **Multiple Communication Patterns**:
  - Publisher/Subscriber: Unidirectional, asynchronous broadcasting for data frames
  - Lossy Publisher/Subscriber: UDP-based multicast (239.0.0.1) that ensures only the latest packet is processed, ideal for high-frequency data where latency is critical
  - Transactional: Synchronous Request/Response pattern for traditional server-client interactions
  
- **Flexible Addressing**: Supports FQDN (resolved via DNS or /etc/hosts), direct IP addresses, and Unix sockets for local communication
- **Automatic Port Management**: Application names are automatically hashed into unique TCP ports, or can be manually specified
- **Standardized Message Objects**: All data is handled through a MessageStructure object supporting common c-types like int, float, string, bytes, char, and long

## Project Structure

```
.
├── CPPLib/                 # C++ Libraries
│   ├── include/            # Header files
│   ├── src/                # Source files
│   └── CMakeLists.txt      # CMake build configuration
├── Doc/                    # Documentation
│   ├── architecture.md     # Architecture and file format specifications
│   ├── api_cpp.md          # C++ API documentation
│   ├── api_python.md       # Python API documentation
│   └── gettingStarted.md   # Getting started guide
├── PythonLib/              # Python Libraries
│   ├── DEFCOM/             # Python modules
│   └── example*            # Example scripts
├── tools/                  # Toolchain scripts
│   ├── defcomtool.py       # Node and launch file creation tool
│   ├── defcombuild.py      # Build tool
│   ├── defcomlaunch.py     # Launch tool
│   └── defcomdump.py       # Packet tracer and generator
├── install.sh              # Installation script
└── install_macos.sh        # macOS installation script
```

## The DEFCOM Toolchain

DEFCOM provides three primary tools for managing projects:

1. **defcomtool**: Used to create new nodes and generate launch files
2. **defcombuild**: Handles building individual nodes or all nodes within a project directory, including environment cleaning
3. **defcomlaunch**: Launches nodes according to the specifications in a launch.defcom file, forwarding output to a central terminal with node-specific prefixes
4. **defcomdump**: A packet tracer and generator for debugging and testing DEFCOM nodes

## Core Components

### C++ Libraries (CPPLib)

The C++ libraries provide the core communication functionality with headers in `include/` and implementations in `src/`. Key components include:

- ChannelMulticast.hpp: Publisher/Subscriber channel implementations
- ChannelLossycast.hpp: Lossy multicast channel implementations  
- ChannelTransactional.hpp: Transactional channel implementations
- FlexibleMessageStructure.hpp: Message object handling
- DefComParser.hpp: DEFCOM file parsing

### Python Libraries (PythonLib)

The Python libraries provide equivalent functionality for Python environments, with modules in the `DEFCOM/` directory.

### DEFCOM File Format

DEFCOM files define communication between nodes with the following structure:

1. **Service Name**: Application name combined with FQDN (e.g., `TestSimpleService@localhost`)
2. **Message Formats**: RequestFormat and ResponseFormat defining data types
3. **Quality of Service**: Optional Priority setting (0-7)

Supported data types:
- int, char, string, bytes, float, long
- Single dimensional arrays (e.g., `int[30]`)
- Strings require fixed length specification (e.g., `string[10]`)

## Communication Patterns

### Publisher/Subscriber Channels

- Unidirectional, asynchronous broadcasting
- Non-blocking publishing, blocking receiving
- Used for broadcasting data to multiple subscribers

### Lossy Publisher/Subscriber Channels

- UDP-based multicast on 239.0.0.1
- Ensures only the latest packet is processed
- Ideal for high-frequency data with latency constraints
- Uses sequence numbers to handle packet ordering

### Transactional Channels

- Synchronous Request/Response pattern
- Traditional server-client interaction
- Client sends request, server responds synchronously

## Installation

To install the DEFCOM framework and its toolchain, run:
```bash
sudo ./install.sh
```

## Getting Started

For detailed getting started instructions, see Doc/gettingStarted.md
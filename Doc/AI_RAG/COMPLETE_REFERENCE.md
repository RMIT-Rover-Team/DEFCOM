# Complete DEFCOM Framework Reference

## Introduction

DEFCOM (Defined Communications) is a lightweight communication framework designed to replace ROS/ROS2 in robotics deployments. It provides a unified toolchain for building, managing, and launching multi-node projects with support for both C++ and Python environments.

## Core Purpose

DEFCOM enables seamless communication between robotics nodes using multiple communication patterns:
- Publisher/Subscriber for broadcasting data
- Lossy Multicast for high-frequency data with latency constraints  
- Transactional (Request/Response) for traditional server-client interactions

## Architecture Overview

### Communication Patterns

1. **Publisher/Subscriber**: Unidirectional, asynchronous communication
   - Data broadcast from one node to multiple subscribers
   - Non-blocking publishing, blocking receiving

2. **Lossy Publisher/Subscriber**: UDP-based multicast (239.0.0.1)
   - Ensures only latest packet is processed
   - Ideal for high-frequency data where latency is critical
   - Uses sequence numbers to handle packet ordering

3. **Transactional**: Synchronous Request/Response pattern
   - Traditional server-client communication
   - Client sends request, server responds synchronously

### Addressing and Port Management

- **Flexible Addressing**: Supports FQDN (DNS or /etc/hosts), IP addresses, and Unix sockets
- **Automatic Port Management**: Application names hashed into unique TCP ports
- **Port Calculation**: `nameToPort(name) = 2000 + (hash(name) MOD 60000)`

### Message Structure

All data is handled through standardized MessageStructure objects supporting:
- int, char, string, bytes, float, long
- Single dimensional arrays (e.g., `int[30]`)
- Strings require fixed maximum length specification

## Project Structure

```
.
├── CPPLib/                 # C++ Libraries
├── Doc/                    # Documentation
├── PythonLib/              # Python Libraries  
├── tools/                  # Toolchain scripts
├── install.sh              # Installation script
└── install_macos.sh        # macOS installation script
```

## Documentation

### Key Documents
1. **Doc/gettingStarted.md** - Getting started guide with quickstart instructions
2. **Doc/architecture.md** - Architecture and file format specifications
3. **Doc/api_cpp.md** - Detailed C++ API reference
4. **Doc/api_python.md** - Detailed Python API reference

### Toolchain Commands
- **defcomtool**: Create nodes and launch files
- **defcombuild**: Build nodes and manage environment
- **defcomlaunch**: Launch multi-node projects
- **defcomdump**: Packet tracing and debugging

## C++ Library Components

### Headers (CPPLib/include/)
- ChannelMulticast.hpp - Publisher/Subscriber and Lossy channels
- ChannelLossycast.hpp - Lossy multicast channels  
- ChannelTransactional.hpp - Transactional channels
- FlexibleMessageStructure.hpp - Message objects
- DefComParser.hpp - DEFCOM file parsing

### Source Files (CPPLib/src/)
- ChannelMulticast.cpp - Publisher/Subscriber implementation
- ChannelLossycast.cpp - LossyCast implementation
- ChannelTransactional.cpp - Transactional implementation
- FlexibleMessageStructure.cpp - Message handling
- DefComParser.cpp - File parsing
- GenericNetWrapper.cpp - Network abstraction
- Multicast.cpp - Multicast handling
- TCPWrapper.cpp - TCP handling
- UnixWrapper.cpp - Unix socket handling

## Python Library Components

### Modules (PythonLib/DEFCOM/)
- ChannelMulticast.py - Publisher/Subscriber channels
- ChannelLossyCast.py - LossyCast channels
- ChannelTransactional.py - Transactional channels
- _FlexibleMessageStructure.py - Message objects
- _DefComParser.py - DEFCOM parsing
- _GenericNetWrapper.py - Network abstraction
- _MultiUDPWrapper.py - Multicast UDP handling
- _TCPWrapper.py - TCP handling
- _UNIXWrapper.py - Unix socket handling

## DEFCOM File Format

### Basic Structure
```
ServiceName: ApplicationName@FQDN
RequestFormat {
    FieldName: Type[ArraySize]
}
ResponseFormat {
    FieldName: Type[ArraySize]
}
```

### Supported Data Types
- **Primitive types**: int, char, string, bytes, float, long
- **Arrays**: Single dimensional only (e.g., `int[30]`)
- **Strings**: Fixed length required (e.g., `string[10]`)

### Quality of Service
```
Priority: 0-7  # 0 = lowest, 7 = highest
```

## Installation

Install with root privileges:
```bash
sudo ./install.sh
```

## Getting Started

1. Create a new node:
```bash
defcomtool newnode cpp MyNode
```

2. Build the node:
```bash
defcombuild node MyNode
```

3. Create launch file:
```bash
defcomtool newlauncher
```

4. Launch project:
```bash
defcomlaunch
```

## API Comparison

### MessageStructure (Common to both languages)
- **Set methods**: setDouble(), setFloat(), setInt(), setLong(), setChar(), setBytes(), setString()
- **Get methods**: getDouble(), getFloat(), getInt(), getLong(), getChar(), getBytes(), getString()

### Channel Types

#### Publisher/Subscriber
- **C++**: MulticastPublisher, MulticastSubscriber
- **Python**: MulticastPublisher, MulticastSubscriber

#### Lossy Publisher/Subscriber  
- **C++**: LossyCastPublisher, LossyCastSubscriber
- **Python**: LossyCastPublisher, LossyCastSubscriber

#### Transactional
- **C++**: TXServerChannel, TXClientChannel
- **Python**: TXServerChannel, TXClientChannel

## Development Best Practices

1. **Consistent DEFCOM Files**: All nodes in a communication group should use the same DEFCOM file
2. **Port Management**: Let the framework handle automatic port assignment when possible
3. **Message Size**: Keep packet sizes ≤ 1500 bytes for TCP/Transactional channels
4. **Error Handling**: Always handle potential connection and communication errors
5. **Resource Management**: Clean up channels properly to avoid resource leaks

## Example DEFCOM File

```
ServiceName: SensorData@localhost
RequestFormat {
    Temperature: float
    Humidity: float
    Timestamp: long
}
ResponseFormat {
    Status: char
    Processed: int
}
Priority: 5
```

## Troubleshooting

### Common Issues
1. **Network connectivity**: Ensure FQDN resolves properly or IP addresses are correct
2. **Port conflicts**: Verify unique application names or manually assign ports
3. **Multicast issues**: Check IGMP querier service on network equipment
4. **File permissions**: Run tools with proper permissions as needed

### Debugging Tools
- **defcomdump**: Packet tracing and generation for debugging
- **Network monitoring**: Use standard networking tools to verify connectivity
- **Logging**: Implement proper logging in your applications
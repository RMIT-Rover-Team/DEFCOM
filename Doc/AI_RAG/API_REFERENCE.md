# DEFCOM API Reference

## MessageStructure Class

The MessageStructure class represents a standardized message object used across all communication channels.

### C++ Methods

- `void setDouble(std::string key, double value, size_t index = 0)` - Sets a double value
- `void setFloat(std::string key, float value, size_t index = 0)` - Sets a float value  
- `void setInt(std::string key, int value, size_t index = 0)` - Sets an int value
- `void setLong(std::string key, long long value, size_t index = 0)` - Sets a long value
- `void setChar(std::string key, char value, size_t index = 0)` - Sets a char value
- `void setBytes(std::string key, uint8_t* data)` - Sets bytes data
- `void setString(std::string key, std::string value)` - Sets a string value

- `double getDouble(std::string key, size_t index = 0)` - Gets a double value
- `float getFloat(std::string key, size_t index = 0)` - Gets a float value
- `int getInt(std::string key, size_t index = 0)` - Gets an int value
- `long long getLong(std::string key, size_t index = 0)` - Gets a long value
- `char getChar(std::string key, size_t index = 0)` - Gets a char value
- `void getBytes(std::string key, uint8_t* dataBuffer)` - Gets bytes data
- `std::string getString(std::string key)` - Gets a string value

### Python Methods

- `setDouble(key: str, value: float, index: int = 0)` - Sets a double value
- `setFloat(key: str, value: float, index: int = 0)` - Sets a float value
- `setInt(key: str, value: int, index: int = 0)` - Sets an int value
- `setLong(key: str, value: int, index: int = 0)` - Sets a long value
- `setChar(key: str, value: bytes, index: int = 0)` - Sets a char value
- `setBytes(key: str, value: bytes)` - Sets bytes data
- `setString(key: str, value: str)` - Sets a string value

- `getDouble(key: str, index: int = 0)` - Gets a double value
- `getFloat(key: str, index: int = 0)` - Gets a float value
- `getInt(key: str, index: int = 0)` - Gets an int value
- `getLong(key: str, index: int = 0)` - Gets a long value
- `getChar(key: str, index: int = 0)` - Gets a char value
- `getBytes(key: str)` - Gets bytes data
- `getString(key: str)` - Gets a string value

## Publisher/Subscriber Channels

### C++ Classes
- `MulticastPublisher` (ChannelMulticast.hpp) - For Publisher/Subscriber communication
- `MulticastSubscriber` (ChannelMulticast.hpp) - For Subscriber communication

### Python Classes
- `MulticastPublisher` (ChannelMulticast.py) - For Publisher/Subscriber communication
- `MulticastSubscriber` (ChannelMulticast.py) - For Subscriber communication

### Methods

#### Publisher
- `MessageStructure getNewMessageObject()` - Creates a new message object
- `void publish(MessageStructure message)` - Publishes a message to subscribers

#### Subscriber  
- `MessageStructure subscribe()` - Blocks and waits for a message from publisher

## Lossy Publisher/Subscriber Channels

### C++ Classes
- `LossyCastPublisher` (ChannelLossycast.hpp) - For lossy broadcast communication
- `LossyCastSubscriber` (ChannelLossycast.hpp) - For lossy subscription communication

### Python Classes
- `LossyCastPublisher` (ChannelLossyCast.py) - For lossy broadcast communication
- `LossyCastSubscriber` (ChannelLossyCast.py) - For lossy subscription communication

### Methods

#### Publisher
- Same as regular Publisher

#### Subscriber
- `MessageStructure subscribe(int strictOrdering)` - Subscribes with optional strict ordering control

## Transactional Channels

### C++ Classes
- `TXServerChannel` (ChannelTransactional.hpp) - For server-side transactional communication
- `TXClientChannel` (ChannelTransactional.hpp) - For client-side transactional communication

### Python Classes
- `TXServerChannel` (ChannelTransactional.py) - For server-side transactional communication
- `TXClientChannel` (ChannelTransactional.py) - For client-side transactional communication

### Methods

#### Server
- `void start()` - Starts the server to handle requests

#### Client
- `MessageStructure getNewRequestObject()` - Creates a new request message object
- `MessageStructure request(MessageStructure request)` - Sends a request and waits for response

## Channel Implementation Details

### C++ Library Structure

Core C++ components:
1. **ChannelMulticast.cpp** - Implements Publisher/Subscriber and Lossy channels
2. **ChannelLossycast.cpp** - Specialized LossyCast implementation  
3. **ChannelTransactional.cpp** - Implements Transactional channels
4. **FlexibleMessageStructure.cpp** - Message object handling
5. **DefComParser.cpp** - DEFCOM file parsing
6. **GenericNetWrapper.cpp** - Network abstraction layer
7. **Multicast.cpp** - Multicast network handling
8. **TCPWrapper.cpp** - TCP network handling
9. **UnixWrapper.cpp** - Unix socket handling

### Python Library Structure

Core Python components:
1. **ChannelMulticast.py** - Publisher/Subscriber channel implementation
2. **ChannelLossyCast.py** - LossyCast channel implementation
3. **ChannelTransactional.py** - Transactional channel implementation
4. **_FlexibleMessageStructure.py** - Message object handling
5. **_DefComParser.py** - DEFCOM file parsing
6. **_GenericNetWrapper.py** - Network abstraction layer
7. **_MultiUDPWrapper.py** - Multicast UDP handling
8. **_TCPWrapper.py** - TCP network handling
9. **_UNIXWrapper.py** - Unix socket handling

## DEFCOM File Format

A DEFCOM file defines communication parameters for a node, including:

### Structure
```
ServiceName: TestSimpleService@localhost
RequestFormat {
    VA: float[2]
    VB: char
}
ResponseFormat {
    Result: int
}
```

### Message Format Specifications
- Supported types: int, char, string, bytes, float, long
- Arrays: Single dimensional only (e.g., `int[30]`)
- Strings: Must specify fixed length (e.g., `string[10]`)
- Packet size: Must be ≤ 1500 bytes (for TCP/Transactional channels)
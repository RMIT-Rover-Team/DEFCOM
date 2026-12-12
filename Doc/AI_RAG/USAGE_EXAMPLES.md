# DEFCOM Usage Examples

## Basic Publisher/Subscriber Example

### C++ Publisher
```cpp
#include <ChannelMulticast.hpp>
#include <FlexibleMessageStructure.hpp>

int main() {
    // Create publisher with DEFCOM file
    MulticastPublisher publisher("my_service.defcom");
    
    // Create message
    MessageStructure message = publisher.getNewMessageObject();
    message.setFloat("VA", 1.0f);
    message.setChar("VB", 'A');
    
    // Publish message
    publisher.publish(message);
    
    return 0;
}
```

### C++ Subscriber  
```cpp
#include <ChannelMulticast.hpp>
#include <FlexibleMessageStructure.hpp>

int main() {
    // Create subscriber with DEFCOM file
    MulticastSubscriber subscriber("my_service.defcom");
    
    // Receive message
    MessageStructure message = subscriber.subscribe();
    
    // Extract data
    float va = message.getFloat("VA");
    char vb = message.getChar("VB");
    
    return 0;
}
```

### Python Publisher
```python
from DEFCOM import MulticastPublisher

# Create publisher with DEFCOM file
publisher = MulticastPublisher("my_service.defcom")

# Create message
message = publisher.getNewMessageObject()
message.setFloat('VA', 1.0)
message.setChar('VB', b'A')

# Publish message
publisher.publish(message)
```

### Python Subscriber
```python
from DEFCOM import MulticastSubscriber

# Create subscriber with DEFCOM file
subscriber = MulticastSubscriber("my_service.defcom")

# Receive message
message = subscriber.subscribe()

# Extract data
va = message.getFloat('VA')
vb = message.getChar('VB')
```

## Lossy Publisher/Subscriber Example

### C++ Publisher
```cpp
#include <ChannelLossycast.hpp>
#include <FlexibleMessageStructure.hpp>

int main() {
    // Create lossy publisher
    LossyCastPublisher publisher("my_service.defcom");
    
    // Create and publish message
    MessageStructure message = publisher.getNewMessageObject();
    message.setFloat("VA", 1.0f);
    publisher.publish(message);
    
    return 0;
}
```

### Python Publisher
```python
from DEFCOM import LossyCastPublisher

# Create lossy publisher
publisher = LossyCastPublisher("my_service.defcom")

# Create and publish message
message = publisher.getNewMessageObject()
message.setFloat('VA', 1.0)
publisher.publish(message)
```

## Transactional Client/Server Example

### C++ Server
```cpp
#include <ChannelTransactional.hpp>
#include <FlexibleMessageStructure.hpp>

void myHandler(MessageStructure request, MessageStructure response) {
    // Process request and build response
    int inputValue = request.getInt("Input");
    response.setInt("Output", inputValue * 2);
}

int main() {
    // Create server
    TXServerChannel server("my_service.defcom", myHandler);
    
    // Start server
    server.start();
    
    return 0;
}
```

### C++ Client
```cpp
#include <ChannelTransactional.hpp>
#include <FlexibleMessageStructure.hpp>

int main() {
    // Create client
    TXClientChannel client("my_service.defcom");
    
    // Create request
    MessageStructure request = client.getNewRequestObject();
    request.setInt("Input", 5);
    
    // Send request and get response
    MessageStructure response = client.request(request);
    int result = response.getInt("Output");
    
    return 0;
}
```

### Python Server
```python
from DEFCOM import TXServerChannel

def my_handler(request, response):
    # Process request and build response
    input_value = request.getInt('Input')
    response.setInt('Output', input_value * 2)

# Create server
server = TXServerChannel("my_service.defcom", my_handler)

# Start server
server.start()
```

### Python Client
```python
from DEFCOM import TXClientChannel

# Create client
client = TXClientChannel("my_service.defcom")

# Create request
request = client.getNewRequestObject()
request.setInt('Input', 5)

# Send request and get response
response = client.request(request)
result = response.getInt('Output')
```

## DEFCOM File Example

```
ServiceName: TestService@localhost
RequestFormat {
    Value: int
    Message: string[20]
}
ResponseFormat {
    Result: int
    Status: char
}
Priority: 3
```

## Project Structure Example

```
MyProject/
├── PublisherNode/
│   ├── COMFILES/
│   │   └── test_service.defcom
│   ├── src/
│   │   └── main.cpp
│   ├── include/
│   └── CMakeLists.txt
├── SubscriberNode/
│   ├── COMFILES/
│   │   └── test_service.defcom
│   ├── src/
│   │   └── main.cpp
│   ├── include/
│   └── CMakeLists.txt
└── launch.defcom
```

## Using the Toolchain

### Creating a new node:
```bash
# Create C++ node
defcomtool newnode cpp MyNode

# Create Python node  
defcomtool newnode py MyNode
```

### Building nodes:
```bash
# Build specific node
defcombuild node MyNode

# Build all nodes
defcombuild all
```

### Launching projects:
```bash
# Create launch file
defcomtool newlauncher

# Launch project
defcomlaunch
```
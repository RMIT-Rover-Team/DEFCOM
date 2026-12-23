#Publish code
from DEFCOM import ChannelLossyCast
from DEFCOM import DefComExceptions
import time

if __name__ == "__main__":
    subscriber = ChannelLossyCast.LossyCastSubscriber("test/basicTest.defcom",1000)

    while True:
        try:
            message = subscriber.subscribe()
            print("One is: {} Two is: {}".format(message.getInt("One"), message.getFloat("Two")))
        except DefComExceptions.TimeoutException:
            print("Timeout")

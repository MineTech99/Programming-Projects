from notifypy import Notify
import os
from datetime import datetime
import time

class Hydration_reminder:
    def __init__(self):
        # Create a notification object
        self.notification = Notify()

        # Set the title and message for the notification
        self.notification.title = "Hydration Reminder!"
        self.notification.message = "Make Sure To Keep Your Body Hydrated!\nThe Reminder is set to go off every 2 hours. Click to change settings!"

        # Set the path to the notification icon
        self.notification.icon = f"{os.path.dirname(__file__)}\Recources\Water_glass.png"

        # Set the timeout for the notification
        self.notification.timeout = 500  # 1 seconds

        # Make Sure this runs without the need of the file

        self.notification.audio = f"{os.path.dirname(__file__)}\Recources\pouring.wav"
        self.main()

    def main(self):
        while True:
            time.sleep(7200)
            self.notification.send()


if __name__ == "__main__":
    Hydration_reminder()
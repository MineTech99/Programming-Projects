import win32com.client

class Shoutout:
    def __init__(self):
        self.speaker = win32com.client.Dispatch("SAPI.SpVoice")
        self.main()

    def main (self):
        names = input("\n\nGive The Names You Want To Give Shoutout To:\nSeprate them by a {comma}, (For Example: Tom, Shubam, Ali...):\n>>> ")
        names_list = names.split(",")
        for name in names_list:
            output = f"\nShoutout to, {name}"
            print(output)
            self.speaker.Speak(output)


if __name__ == "__main__":
    Shoutout()

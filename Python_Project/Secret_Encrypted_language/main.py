class Secret_Language:
    def __init__(self):
        self.alphabet = {"a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u",
            "v", "w", "x", "y", "z"}
        self.main()  # Call the main method directly

    def random_letters(self):
        output_list = []
        output_string = ""
        while len(output_list) <= 2:
            letters = self.alphabet.pop()
            output_list.append(letters)
            self.alphabet.add(letters)

        for letters in output_list:
            output_string = output_string + letters

        return output_string

    def main(self):
        choice = ""
        while True:
            if choice.lower() == "quit":
                    break
            message = input("Input your Message:\n>>> ")
            while True:
                choice = input("\nDo you want to Encode, Decode or Quit?\n>>> ")
                if choice.lower() == "encode":
                    output = self.encode(message)
                    print(f"\nDone! Your output is:\n{output}\n")
                    break
                elif choice.lower() == "decode":
                    output = self.decode(message)
                    print(f"\nDone! Your output is:\n{output}\n")
                    break
                elif choice.lower() == "quit":
                    break
                else:
                    print("Invalid Input!")
            

    def encode(self, message):
        decompiled_message = message.split()
        encoded_message_list = []
        encoded_message_string = ""
        for word in decompiled_message:
            if len(word) > 2:
                rn1 = self.random_letters()
                rn2 = self.random_letters()
                word = word[1:len(word)] + word[0]
                word = rn1 + word + rn2

            elif len(word) <= 2:
                if len(word) > 1:
                    word = word[1] + word[0]
            encoded_message_list.append(word)

        for words in encoded_message_list:
            encoded_message_string = encoded_message_string + " " + words

        return encoded_message_string[1:len(encoded_message_string)]

    @staticmethod
    def decode(message):
        decompiled_message = message.split()
        decoded_message_list = []
        decoded_message_string = ""
        for word in decompiled_message:
            if len(word) > 2:
                word = word[-4] + word[3:-4]
            elif len(word) == 2:
                word = word[1] + word[0]
            decoded_message_list.append(word)

        for words in decoded_message_list:
            decoded_message_string = decoded_message_string + " " + words

        return decoded_message_string[1:len(decoded_message_string)]


# Create an instance of Program
if __name__ == "__main__":
    Secret_Language()

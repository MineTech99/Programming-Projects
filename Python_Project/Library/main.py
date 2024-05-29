# Write a Library class with no_of_books and books as two instance variables. Write a program to create
# a library from this Library class and show how you can print all books, add a book and get the number
# of books using different methods. Show that your program persist the books after the program
# is stopped!



class Books:
    def __init__(self):
        self.books = {"Harry Potter 1": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Donec eu eros orci\n"
                                        "Mauris id felis nec sapien cursus imperdiet. Quisque nisi elit, pharetra ne\n"
                                        "blandit eu, varius sed nunc.\n\nLorem ipsum dolor sit amet, consectetu\n"
                                        "adipiscing elit. Phasellus viverra, dui sed pretium vehicula\n"
                                        "odio nunc efficitur mauris, quis suscipit erat.",
                      "Harry Potter 2": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Donec eu eros orci\n"
                                        "Mauris id felis nec sapien cursus imperdiet. Quisque nisi elit, pharetra ne\n"
                                        "blandit eu, varius sed nunc. Lorem ipsum dolor sit amet, consectetu\n"
                                        "adipiscing elit. Phasellus viverra, dui sed pretium vehicula, odio nun\n"
                                        "efficitur mauris, quis suscipit erat.\n\nLorem ipsum dolor sit amet\n"
                                        "consectetur adipiscing elit. Phasellus viverra, dui sed pretium vehicula, odio"
                                        "\nnunc efficitur mauris, quis suscipit erat\n\nLorem ipsum dolor sit amet\n"
                                        "consectetur adipiscing elit. Phasellus viverra, dui sed pretium vehicula, odio"
                                        "\nnunc efficitur mauris, quis suscipit erat",
                      "Harry Potter 3": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Donec eu eros orci\n"
                                        "Mauris id felis nec sapien cursus imperdiet. Quisque nisi elit, pharetra nec "
                                        "\nblandit eu, varius sed nunc. Lorem ipsum dolor sit amet, consectetur \n"
                                        "adipiscing elit. Phasellus viverra, dui sed pretium vehicula, \n"
                                        "odio nunc efficitur mauris, quis suscipit erat.\n\nLorem ipsum dolor sit amet,"
                                        "\nconsectetur adipiscing elit. Phasellus viverra, dui sed pretium vehicula, od"
                                        "\nio nunc efficitur mauris, quis suscipit erat."
                      }
        self.no_of_books = len(self.books)
        self.main()

    def main(self):
        print(f"There are in total {self.no_of_books} books in the library.")
        for i, book in enumerate(self.books, start=1):
            print(f"{i}: {book}")

        while True:
            decision = input("\n\nDo you want to read (type: read) one, add (type: add) your own or Quit (type: quit)?\n>>> ")

            if decision.lower() == "add":
                addition_title = input("\nState the title of your book: \n>>> ")
                print("\nType the paragraphs of the book:\nYou can change paragraphs by pressing {ENTER}\n"
                      "Type (FINISH) on new line to finish the book.")
                addition_text_l = []
                while True:
                    inputs = input(">>> ")
                    if not (inputs.lower() == "finish"):
                        addition_text_l.append(inputs)
                    else:
                        break
                addition = {addition_title: self.convert_message_to_string(addition_text_l)}
                self.books.update(addition)

            elif decision.lower() == "read":
                while True:
                    print("")
                    for key in self.books.keys():
                        print(key)
                    book_read_key = input("\nBy the key of the book, which one do you want to read?\n>>> ")
                    found = False  # Flag to indicate if the book key is found

                    for key in self.books.keys():
                        if key == book_read_key:
                            print(f"\n{self.books[book_read_key]}")
                            found = True  # Set flag to True
                            break

                    if not found:  # Check the flag after the loop
                        print("Invalid Key, Try Again!")
                        continue
                    break
            elif decision.lower() == "quit":
                break

            else:
                print("Invalid Input, Try Again!")

    def convert_message_to_string(self, message_list):
        message_output = ""
        for i, message in enumerate(message_list):
            if i != 0:
                message_output += "\n\n" + message
            else:
                message_output += message
        return message_output
    

if __name__ == "__main__":
    Books()

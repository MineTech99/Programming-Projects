from PDF_Merger.main import PDF_Merger_Class
from RPS_Game.main import RPS_Game_Class
from Secret_Encrypted_language.main import Secret_Language
from Library.main import Books
from News_App.main import News_App
from Clearing_Clutter.main import Clutter_Cleaning
from Shoutout_challenge.main import Shoutout
import os


class Program:
    def __init__(self):
        self.root_dirs = self.list_dirs('Python_Project')
        self.main()  # Call the main method directly
    
    @staticmethod
    def list_dirs(folder):
        exclude_dirs = ['.idea', 'venv']
        return [d for d in os.listdir(folder) if os.path.isdir(os.path.join(folder, d)) and d not in exclude_dirs]

    def main(self):
        while True:
            print("\n\nWelcome to My Python Projects!\n"
                  "What would you like to do, Today?\n")
            
            for i, project in enumerate(self.root_dirs, start=1):
                if not (project == "venv" or project == ".idea"):
                    print(f"   {i}. {project}")
            print(f"   {i + 1}. Exit")

            choice = input("\nEnter The Number of Project!\n>>> ")
            if choice == "1":
                Clutter_Cleaning()
            elif choice == "2":
                Books()
            elif choice == "3":
                News_App()
            elif choice == "4":
                PDF_Merger_Class()
            elif choice == "5":
                RPS_Game_Class()
            elif choice == "6":
                Secret_Language()
            elif choice == "7":
                Shoutout()
            elif choice == "8":
                break
            else:
                print("Invalid Choice!")


if __name__ == "__main__":
    Program()

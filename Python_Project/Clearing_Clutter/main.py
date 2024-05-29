# 1 Write a program to clear the clutter inside a folder on your computer.
# 2 You should use os module to rename all the png images from 1.png all the way till n.png where n
# is the number of png files in that folder. Do the same for other file formats.

# Clutter_Cleaning/clutter_cleaning.py

import os
import shutil as sh
from time import time

class Clutter_Cleaning:
    def __init__(self):
        # Get the directory of the current file
        self.base_dir = os.path.dirname(__file__)
        self.clutter_dir = os.path.join(self.base_dir, "Clutter")
        self.test_examples_dir = os.path.join(self.base_dir, "Test Examples")

        if not os.path.exists(self.clutter_dir):
            os.mkdir(self.clutter_dir)
            print("\n\nNote: Clutter Directory Created!")
        
        else:
            if "Cheat Enginr.lnk" or "Adobe Acrobat.lnk" or "Instagram.lnk" in os.listdir(self.clutter_dir):
                sh.rmtree(self.clutter_dir)
                os.mkdir(self.clutter_dir)


        if len(os.listdir(self.clutter_dir)) == 0:
            for file in os.listdir(self.test_examples_dir):
                sh.copy(os.path.join(self.test_examples_dir, file), os.path.join(self.clutter_dir, file))
            print("\nNote: There are *NO FILES* in the {Clutter directory}, So files from {Test Examples} are being *BORROWED*.")

        self.total_files_in_dir = os.listdir(self.clutter_dir)
        self.png, self.txt, self.jpg, self.lnk, self.others = 0, 0, 0, 0, 0

        self.main()

    def cleaning(self):
        print("\n")
        self.png, self.txt, self.jpg, self.others = 0, 0, 0, 0
        for file in self.total_files_in_dir:
            if file.endswith(".png"):
                print(f"    {file}    ---->    {self.png + 1}.png")
                os.rename(os.path.join(self.clutter_dir, file), os.path.join(self.clutter_dir, f"{self.png + 1}.png"))
                self.png += 1
            elif file.endswith(".jpg"):
                print(f"    {file}    ---->    {self.jpg + 1}.jpg")
                os.rename(os.path.join(self.clutter_dir, file), os.path.join(self.clutter_dir, f"{self.jpg + 1}.jpg"))
                self.jpg += 1
            elif file.endswith(".txt"):
                print(f"    {file}    ---->    {self.txt + 1}.txt")
                os.rename(os.path.join(self.clutter_dir, file), os.path.join(self.clutter_dir, f"{self.txt + 1}.txt"))
                self.txt += 1
            else:
                print(f"    {file}    ---->    *Conversion Unsuccessful* (Unrecognizable File Type)")
                self.others += 1

    def main(self):
        print(f"\n\nThere are in total {len(self.total_files_in_dir)} file(s) in the Clutter Directory.\n")
        for i, file in enumerate(self.total_files_in_dir, start=1):
            print(f"    {i}. {file},")
            if file.endswith(".png"):
                self.png += 1
            elif file.endswith(".jpg"):
                self.jpg += 1
            elif file.endswith(".txt"):
                self.txt += 1
            else:
                self.others += 1

        print(f"\nThere are in Total,\n\n    {self.png} png(s),\n    {self.jpg} jpg(s),\n    {self.txt} txt(s),\n    {self.others} other files.\n")
        input("Start the Cleaning?\n>>> ")

        start_time = time()
        self.cleaning()
        print(f"\nThe Process Completed Successfully in {str(time() - start_time)[:5]} seconds.!\n\n    There were {len(self.total_files_in_dir) - self.others} Successful Conversions,\n    And {self.others} Failed!")


if __name__ == "__main__":
    Clutter_Cleaning()


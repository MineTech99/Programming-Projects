# Write a program to manipulate pdf files using pyPDF. Your programs should be able to merge multiple pdf files into a single pdf.
# You are welcome to add more functionalities
# pypdf is a free and open-source pure-python PDF library capable of splitting, merging, cropping, and transforming the pages of PDF files.
# It can also add custom data, viewing options, and passwords to PDF files. pypdf can retrieve text and metadata from PDFs as well.

# PDF_Merger/pdf_merger.py

import os
import shutil
from pypdf import PdfWriter, PdfReader
from time import time

class PDF_Merger_Class:
    def __init__(self):
        # Get the directory of the current file
        self.base_dir = os.path.dirname(__file__)
        self.merger = PdfWriter()
        
        # Construct paths relative to the current file's directory
        self.all_pdfs_dir = os.path.join(self.base_dir, "All PDFs")
        test_examples_dir = os.path.join(self.base_dir, "Test Examples")
        self.delete_existing_merged_pdf()  # Delete existing merged PDF if it exists
        
        if not os.path.exists(self.all_pdfs_dir):
            os.mkdir(self.all_pdfs_dir)
            print("\nNote: {All PDFs} Directory Created!")

        if len(os.listdir(self.all_pdfs_dir)) == 0:
            for file in os.listdir(test_examples_dir):
                shutil.copy(os.path.join(test_examples_dir, file), os.path.join(self.all_pdfs_dir, file))
            print("Note: There are *NO FILES* in the {All PDFs}, So files from {Test Examples} are being *BORROWED*.")
        
        self.total_files_in_dir = os.listdir(self.all_pdfs_dir)
        print(f"\nThere are {len(self.total_files_in_dir)} files in {{All PDFs}} Folder.")
        for i, file in enumerate(self.total_files_in_dir, start=1):
            print(f"{i}. {file}")
        
        self.unsuccessful = []
        
        input("\nStart Merging?\n>>> ")
        
        start_time = time()
        

        self.main(self.all_pdfs_dir)

        print(f"\nDone Merging!\nAll PDFs Merged in {str(time() - start_time)[:5]} seconds.\n")
        
        if self.unsuccessful:
            print("\nThe following files were not merged due to errors:")
            for file in self.unsuccessful:
                print(f"- {file}")
        
        shutil.move("Merged PDF.pdf", os.path.join(self.all_pdfs_dir, "Merged PDF.pdf"))

    def main(self, all_pdfs_dir):
        for pdf in self.total_files_in_dir:
            if not pdf.endswith(".pdf"):
                self.unsuccessful.append(pdf)
                continue
            with open(os.path.join(all_pdfs_dir, pdf), "rb") as pdf_file:
                    self.merger.append(PdfReader(pdf_file))
            
        self.merger.write("Merged PDF.pdf")

    def delete_existing_merged_pdf(self):
        merged_pdf_path = os.path.join(self.all_pdfs_dir, "Merged PDF.pdf")
        if os.path.exists(merged_pdf_path):
            os.remove(merged_pdf_path)
            print(f"Existing 'Merged PDF.pdf' has been deleted.\n")


if __name__ == "__main__":
    PDF_Merger_Class()

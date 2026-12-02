# barcodes67x7

A simple way to print sequential barcodes for microplates commonly used in microbiology labs on sheets of 67 mm x 7 mm labels such as the LabTAG Cryo-LazrTAG RCL-11T1

1. Install a software package that provides `pdflatex` such as [MacTex](https://www.tug.org/mactex/) or [MikTex (for Windows)](https://miktex.org/) and ensure `pdflatex` is on the system PATH (can be used in a terminal regardless of the current directory).
1. Download [code128.tex](https://www.ctan.org/pkg/code128) from Comprehensive Tex Archive Network into this directory/folder.
1. Modify the `formatString` in `microplate-labels.py` as needed for your barcodes according to the [python format string syntax](https://docs.python.org/library/string.html#formatstrings), maintaining a single integer replacement field and producing an ASCII alphanumeric string 14 characters long.
1. Run the script with a single argument specifying the first of the sequential integers for your barcodes, i.e. `./microplate-labels.py 100`
1. It will generate several files including `texput.pdf`. Open `texput.pdf` and print it at 100% Scale / Actual Size.

**Only tested on Windows so far; pull requests with changes for compatibility with other OSs are welcome.**

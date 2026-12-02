#!/usr/bin/env python

import itertools, shutil, subprocess

latexBegin = r'''\documentclass{article}
\usepackage[total={206.56mm,270mm}, top=4.7mm, left=4.67mm]{geometry}
\usepackage{code128}
\setlength\parindent{0mm}
\setlength\tabcolsep{1mm}
\renewcommand{\arraystretch}{1.664}
\begin{document}

\input code128
\X=0.206mm
\barheight=3.0mm
\newcommand{\wellplatelabel}[1]{\parbox{67mm}{\centering\parbox{32mm}{\centering\fontsize{5}{5}\selectfont #1 \code{#1}}}}

\begin{tabular}{@{}ccc@{}}
'''

latexEnd = r'''\end{tabular}

\end{document}
'''

def writeBarcodeLatex(latexStream, formatString, firstNumber=None):
    if firstNumber is None: firstNumber = 1
    latexStream.write(latexBegin)
    for n, h in zip(range(firstNumber, firstNumber+114), itertools.cycle(range(3))):
        assert(n>=0)
        barcodeValue = formatString.format(n)
        assert(barcodeValue.isalnum())
        assert(len(barcodeValue) == 14)
        latexStream.write(r' \wellplatelabel{' + barcodeValue + r'} ')
        latexStream.write('\\\\\n' if h == 2 else '&')
    latexStream.write(latexEnd)

def writeBarcodePDF(formatString, firstNumber=None):
    pdflatexPath = shutil.which('pdflatex')
    try:
        pdflatexProcess = subprocess.Popen(pdflatexPath, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
        writeBarcodeLatex(pdflatexProcess.stdin, formatString, firstNumber)
    finally:
        pdflatexProcess.stdin.close()
        try:
            pdflatexProcess.wait(5)
        except TimeoutExpired:
            pdflatexProcess.kill()
            pdflatexProcess.wait()

if __name__ == "__main__":
    writeBarcodePDF('Barcode{:07d}')

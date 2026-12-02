#!/usr/bin/env python

import argparse, barcodes67x7

formatString = 'BIOME{:09d}'

parser = argparse.ArgumentParser(description='Generates a PDF of sequential barcodes for microplates for the Berkeley Initiative for Optimized Microbiome Editing to be printed on a 8.5in-11in sheet of 114 67mm-7mm labels, such as the LabTAG Cryo-LazrTAG RCL-11T1.')

parser.add_argument('firstNumber', type=int)
args = parser.parse_args()

barcodes67x7.writeBarcodePDF(formatString, args.firstNumber)
print('Open texput.pdf and print it at "100% Scale" / "Actual Size".')

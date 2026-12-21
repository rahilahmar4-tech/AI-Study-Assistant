# AI Study Assistant

**Developed by Rahil Ahmar**

## Week 1 – Prepare the Notes

## Project Overview

This project extracts text from PDF documents, cleans unnecessary content, and converts it into searchable text chunks for an AI-powered study assistant.

## Technologies Used

- Python
- PyMuPDF
- Google Colab
- JSON
- GitHub

## Features

- PDF text extraction
- Text cleaning
- Removal of headers and footers
- Text chunking
- Metadata preservation
- Keyword-based searching

## Input Files

- Lists.pdf
- Strings.pdf

## Output

```text
Lists.pdf page 1 - 1 | words 320
Strings.pdf page 1 - 1 | words 317
Search result: Strings.pdf 1
```

## Results

| Parameter | Result |
|-----------|--------|
| PDF Files Processed | 2 |
| Total Chunks | 2 |
| Total Words | 637 |
| Output Format | JSON |
| Status | Successful |

## Output File

[View chunks.json](chunks.json)

## How to Run

```bash
pip install -r requirements.txt
python prepare.py
```

## Learning Outcomes

- PDF processing using Python
- Text preprocessing and cleaning
- Text chunking techniques
- JSON data handling
- GitHub project management

## Author

**Rahil Ahmar**  
B.Tech Bioinformatics  
SHUATS

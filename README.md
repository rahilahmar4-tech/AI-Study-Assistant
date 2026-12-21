# AI Study Assistant

**Developed by Rahil Ahmar**

## Week 1 – Prepare the Notes
# Week 1 | Prepare the notes
Rahil Ahmar

## Google Colab
Open Prepare_notes.ipynb at https://colab.research.google.com using File > Upload notebook. Run all cells and select both PDFs from notes when prompted. The last cell downloads chunks.json. Use a fresh runtime for a different set of notes.

## Local run
From this folder run:
```
python -m pip install -r requirements.txt
python prepare.py
```
Replace the sample PDFs in notes with your own text-based PDFs if needed. Scans require OCR. Review extracted text because repeated edge lines can sometimes be meaningful.

## Method
The two original Python study sheets cover lists and strings. PyMuPDF reads pages in order. The script strips page numbers, the sample header and repeated edge lines, then normalises whitespace. Each document is split independently into windows of up to 400 words with 50 words repeated between adjacent windows. A final window may be shorter. Both sample documents fit in a single window each. Each JSON record includes the source filename, first and last page (starting at 1), ID, word count and text. Search matches all query words regardless of case.

## Submission
Upload this extracted folder under week1 in your GitHub repository. Open the folder on GitHub and copy its URL. Check that the reviewer can access it.

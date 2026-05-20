# AI Document Analyzer

An AI-powered document analysis application built with Python and Streamlit. The project allows users to upload PDF and DOCX files, extract text, and process the content for analysis and summarization.

---

## Features

- Upload PDF and DOCX documents
- Extract text from files
- AI/NLP-based document analysis
- Document summarization
- Clean and simple user interface
- Fast text extraction using PyMuPDF

---

## Technologies Used

- Python
- Streamlit
- PyMuPDF (fitz)
- python-docx
- Natural Language Processing (NLP)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/ahmedRakha/document-analyzer.git
```

Move into the project folder:

```bash
cd document-analyzer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Project

Start the Streamlit application:

```bash
streamlit run app.py
```

---

## Example Usage

1. Upload a PDF or DOCX file
2. The system extracts text from the document
3. AI processing analyzes the content
4. Results are displayed on the screen

---

## Example Code

```python
import fitz

def extract_pdf_text(file):

    doc = fitz.open(stream=file.read(), filetype="pdf")

    text = ""

    for page in doc:
        text += page.get_text()

    return text
```

---

## Future Improvements

- Semantic search
- Chat with documents
- OCR support
- Multi-language support
- Authentication system
- Database integration

---

## Screenshots

<img width="1911" height="945" alt="image" src="https://github.com/user-attachments/assets/8546e0d7-7206-43e8-9549-c06ce5ec8967" />
<img width="1881" height="766" alt="image" src="https://github.com/user-attachments/assets/5a541c92-9a78-4f56-b8ec-66899db4293d" />
<img width="1911" height="860" alt="image" src="https://github.com/user-attachments/assets/34ebf1a9-4e71-4278-be49-ab07307e0c96" />
<img width="1882" height="922" alt="image" src="https://github.com/user-attachments/assets/865bd19c-be11-4d81-9540-d6fc2f715ed0" />





## Author

Ahmed Adel


# Document QA Assistant

A beginner Python project that manages a small collection of documents. It classifies documents by length, counts words, finds the longest and shortest documents, searches by name, and saves and loads data as JSON.

It is the first step toward a question-answering assistant that can answer questions about documents.

## Features

- Stores documents as Python dictionaries (name, pages, category, author)
- Classifies each document as a **Long Document** (more than 20 pages) or a **Short Document**
- Adds text content to every document
- Counts the words in each document
- Finds the documents with the **maximum** and **minimum** word count
- Searches for a document by its name
- Saves all documents to `documents.json` and loads them back
- Filters documents by word count

## Project Structure

| File | Description |
|------|-------------|
| `document_manager.py` | Version 1: my learning notebook with experiments and notes |
| `document_manager_version2.py` | Version 2: the clean, final version |
| `documents.json` | JSON file created by the program, which stores the documents |
| `.gitignore` | Files that Git should ignore |

## Versions

Both versions do the same job. They differ in how the code is written.

**Version 1: `document_manager.py`**
Written while learning, so it works like a notebook:
- Many commented-out experiments and test prints (for example `print(type(...))`)
- Comments explaining Python and JSON concepts (`json.dump`, `json.load`, file modes `r`, `w`, `a`)
- Some things are done in more than one way:
  - `get_page_count` is defined twice
  - `get_document_info` is defined twice, with different return values
  - Content is added to the documents in two ways: `range(len(...))` and `enumerate`
  - The JSON file is loaded twice before filtering
- Extra prints, so its output has more lines than Version 2

**Version 2: `document_manager_version2.py`**
The cleaned-up version:
- The code is split into 11 numbered sections with clear headers
- Every function is defined once and written in one way
- Content is added with `enumerate` only
- The JSON file is loaded once
- No unused experiments, so the output is short and clear

Run Version 2 for the project. Read Version 1 to see the learning steps.

## Requirements

- Python 3.8 or newer
- No extra libraries. It uses only the built-in `json` module.

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/melikabeh/document-qa-assistant.git
   cd document-qa-assistant
   ```
2. Run the program:
   ```bash
   python document_manager_version2.py

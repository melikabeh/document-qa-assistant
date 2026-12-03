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
| `document_manager.py` | First version of the document manager |
| `document_manager_version2.py` | Final version of the document manager |
| `documents.json` | JSON file created by the program, which stores the documents |
| `hello.py` | Small example of the search feature |
| `.gitignore` | Files that Git should ignore |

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
   ```

## How It Works

1. **Create documents**: a list of dictionaries, each with `name`, `pages`, `category`, and `author`.
2. **Define functions**:
   - `get_page_count(doc)` returns the number of pages.
   - `document_classify(pages)` returns "Long Document" if pages > 20, otherwise "Short Document".
   - `get_document_report(doc)` returns the name, page count, and classification.
3. **Generate reports**: prints a report for every document.
4. **Add content**: gives each document a short text.
5. **Word count**: splits each text into words and stores the count in `word_count`.
6. **Max and min**: finds the documents with the most and fewest words.
7. **Search by name**: prints the content of a document that matches a given name.
8. **Save to JSON**: writes all documents to `documents.json`.
9. **Load from JSON**: reads the file back into Python.
10. **Filter**: keeps only documents with more than 8 words.

## Example Output

```text
('report.pdf', 20, 'Short Document')
('contract.pdf', 15, 'Short Document')
('invoice.pdf', 30, 'Long Document')
...
Document with maximum words: Data Science
Maximum word count: 12
Document with minimum words: Power BI
Minimum word count: 6
JSON file created successfully!
Filtered Documents:
contract.pdf 9
Python Tutorial 11
Data Science 12
Machine Learning 10
```

## Future Plans

- Ask questions about a document and get answers (the "QA" part)
- Let the user type the document name to search for
- Search by keyword inside the content
- Read real PDF or text files instead of a fixed list

## Author

Melika Beheshti: [github.com/melikabeh](https://github.com/melikabeh)

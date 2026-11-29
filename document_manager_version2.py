import json

# ==========================================
# 1. Create Documents
# ==========================================

documents = [
    {
        "name": "report.pdf",
        "pages": 20,
        "category": "finance",
        "author": "Sara"
    },
    {
        "name": "contract.pdf",
        "pages": 15,
        "author": "Omid",
        "category": "legal"
    },
    {
        "name": "invoice.pdf",
        "pages": 30,
        "author": "Omid",
        "category": "finance"
    },
    {
        "name": "Python Tutorial",
        "pages": 20,
        "category": "programming",
        "author": "John"
    },
    {
        "name": "Data Science",
        "pages": 35,
        "category": "AI",
        "author": "Sara"
    },
    {
        "name": "Machine Learning",
        "pages": 15,
        "category": "AI",
        "author": "Alex"
    },
    {
        "name": "Power BI",
        "pages": 150,
        "category": "Dashboard",
        "author": "Melika"
    }
]

# ==========================================
# 2. Define Functions
# ==========================================

def get_page_count(doc):
    return doc["pages"]


def document_classify(pages):
    if pages > 20:
        return "Long Document"
    else:
        return "Short Document"


def get_document_report(doc):
    pages = get_page_count(doc)
    category = document_classify(pages)

    return doc["name"], pages, category


# ==========================================
# 3. Generate Document Reports
# ==========================================

for doc in documents:
    print(get_document_report(doc))


# ==========================================
# 4. Add Content to Documents
# ==========================================

contents = [
    "Python is used for data analysis and scientist.",
    "Data science combines statistics and programming it is useful.",
    "Machine Learning learns patterns from data is helpful.",
    "SQL in abbreviation of Structured Query Language so learn it Faster.",
    "Power BI is good tools for create dashboards That you should know.",
    "Data Scientist is one of major of statistics and math.",
    "BI Developer is my favorite jobs."
]

for index, doc in enumerate(documents):
    doc["content"] = contents[index]


# ==========================================
# 5. Calculate Word Count
# ==========================================

for doc in documents:
    words = doc["content"].split()
    doc["word_count"] = len(words)


# ==========================================
# 6. Find Document with Maximum Word Count
# ==========================================

max_word_count = max(doc["word_count"] for doc in documents)

for doc in documents:
    if doc["word_count"] == max_word_count:
        print("Document with maximum words:", doc["name"])
        print("Maximum word count:", doc["word_count"])


# ==========================================
# 7. Find Document with Minimum Word Count
# ==========================================

min_word_count = min(doc["word_count"] for doc in documents)

for doc in documents:
    if doc["word_count"] == min_word_count:
        print("Document with minimum words:", doc["name"])
        print("Minimum word count:", doc["word_count"])


# ==========================================
# 8. Search Document by Name
# ==========================================

search_name = "Python Tutorial"

for doc in documents:
    if doc["name"] == search_name:
        print("Document content:", doc["content"])


# ==========================================
# 9. Save Documents to JSON File
# ==========================================

with open("documents.json", "w") as file:
    json.dump(documents, file, indent=4)

print("JSON file created successfully!")


# ==========================================
# 10. Load Documents from JSON File
# ==========================================

with open("documents.json", "r") as file:
    loaded_documents = json.load(file)


# ==========================================
# 11. Filter Documents by Word Count
# ==========================================

filtered_documents = []

for doc in loaded_documents:

    if doc["word_count"] > 8:

        filtered_documents.append(doc)

print("Filtered Documents:")

for doc in filtered_documents:

    print(doc["name"], doc["word_count"])
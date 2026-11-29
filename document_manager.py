import json
# کدهای پایتون و دستورهای ما
#documents = ["report.pdf","contract.pdf","invoice.pdf"]
#for document in documents: 
#   print(document)

#print(len(documents))

#document = {
#    "name" : "report.pdf",
#    "pages" : 20,
#    "Category": "Finance"
#}
#####################################################
# Combine dictionary and List 
documents = [
  {
      "name" : "report.pdf",
      "pages" : 20,
      "category":"finance",
      "author": "Sara"
  },
  {
      "name" : "contract.pdf",
      "pages":15,
      "author": "omid",
      "category":"legal"
  },
  {
      "name":"invoice.pdf",
      "pages":30,
      "author": "omid",
      "category":"finance"
  },
  {
      "name" :"Python Tutorial",
      "pages" : 20,
      "category": "programming",
      "author": "John"
  },
  {
       "name" :"Data Science",
       "pages" : 35,
       "category": "AI",
       "author": "Sara"
  },
  {
      "name" :"Machine Learning",
      "pages" : 15,
      "category": "AI",
      "author": "Alex"
  },
  {
       "name" :"Power BI",
            "pages" : 150,
            "category": "Dashboard",
            "author": "Melika"
  },
]
######################################################
# For Loop
#for document in documents: 
#    print(document)


#for doc in documents:
#    print(doc["name"])
#    print(doc["category"])
#    print(doc["pages"])

#print(type(documents))
#print(type(documents["name"]))

# Got Error because first we should write index and after that write the key of dictionary

#######################################################
# Type mode for different documents
print(type(documents))
print(type(documents[0]["name"]))
#print(type(documents[1]["pages"]))
#print(type(documents[2]["category"]))
#######################################################
# Index of documents
#print(documents[0]["name"])
#print(documents[1]["pages"])
#print(documents[2]["author"])
#print(documents[0]["category"])
#print(len(documents))

#######################################################
# Combine for loop and if 
for doc in documents:
        if(doc["pages"]>20):
         print("long Documnet")
        else:
             print("Short Document")

#######################################################
# get number of page for each document

def get_page_count(doc):
     #for doc in documents:
     # We don't need for loop 
    return doc["pages"]

# get_page_count(0)
# It should be return a document name not index
print(get_page_count(documents[0]))
########################################################
# get number of page for second documnet 
def get_page_count_second_doc ():
    return documents[1]["pages"]

print(get_page_count_second_doc())
########################################################

# return name of document 
def get_document_name(doc):
    return doc["name"]

print(get_document_name(documents[1]))

# return name and pages of documents
def get_document_info(doc): 
    return doc["name"], doc["pages"]
#######################################################
# Print type of Result
print(get_document_info(documents[1]))
result = get_document_info(documents[1])
print(type(result))
#######################################################
# Multiple Return Values
name, pages = get_document_info(documents[1])
print("Document:", name)
print("Pages:", pages)
########################################################

# Function should work with its input not another variable 
def get_document_info(doc):
    return doc["pages"],doc["category"],doc["name"]



pages,category,name = get_document_info(documents[0])

print(pages)
print(category)
print(name)

##############################################################
# Function for return info of the third one of document
def get_document_info_third_one(doc):
    return doc["name"],doc["pages"],doc["category"]

name,pages,category = get_document_info_third_one(documents[2])
print(name)
print(pages)
print(category)
##############################################################

# Use the output of function for another function 
def get_page_count(doc):
    return doc["pages"]
# Documents is a list so when we want to write their arguments we should write in []

pages = get_page_count(documents[2])

def document_classify(pages):
    if(pages>20):
        return "Long Document"
    else :
        return "Short Document"

result = document_classify(pages)
print(result)    

def get_document_report(doc):
    pages = get_page_count(doc)
    category = document_classify(pages)

    return doc["name"], pages, category

# in for loop we should write the input of loop to the loop with the same name 
# output is the information of documents
for document in documents:
 print(get_document_report(document))

####################################################################
# Add Content Arguments to documents
for doc in documents:
    doc["content"] = ""

print(documents)
####################################################################
# Print number of document in documents
print(len(documents))

####################################################################
# Print name and content of document 
for doc in documents:
    print(doc["name"], doc["content"])

####################################################################
# Write the Content list 
contents = ["Python is used for data analysis and scientist.",
           "Data science combines statistics and programming it is useful.",
           "Machine Learning learns patterns from data is helpful.",
           "SQL in abrevation of Structured Quary Language so learn it Faster.",
           "Power BI is good tools for create dashboards That you should know.",
           "Data Scientist is one of major of statistics and math.",
           "BI Developer is my favorite jobs."]

print(len(documents))
print(len(contents))


# Add each content to each documnets with two ways 
# First way : Using range and len 

for index in range(len(documents)):
    documents[index]["content"] = contents[index]

# Second Way : Using Enumerate
    
for index, doc in enumerate(documents): 
    doc["content"] = contents[index]
    print(index, doc["name"])
######################################################################
# Usage of Split() and len in count of words in text (Example)
text = " Python is used for data analysis" 
words = text.split()

print(words)
print(len(words))
#######################################################################
# Add Filed of Word_content 
for doc in documents: 
    words = doc["content"].split()
    print(words, len(words))
#######################################################################
# Add Word_content to dictionary 
# Each documents have which name and word_content 
for doc in documents:
    words = doc["content"].split()
    doc["word_count"] = len(words)
    print(doc["name"], doc["word_count"])
#######################################################################
# Find a documnet with maximum number of word_count 
max_word_count = max(doc["word_count"] for doc in documents)

for doc in documents:
    if doc["word_count"] == max_word_count:
        print("Documents: ", doc["name"])
        print("Max word count:", doc["word_count"])
#######################################################################
# Find a documnet with minimum number of word_count 
min_word_count = min(doc["word_count"] for doc in documents)

for doc in documents: 
    if doc["word_count"] == min_word_count:
        print("Documents: ", doc["name"])
        print("Min word count:", doc["word_count"])
#########################################################################

# Add Search feature to project that is important fo Intelligent Documents Assistant 
search_name = "Python Tutorial"
for doc in documents:
    if doc["name"] == search_name:
        print(doc["content"])
##########################################################################
# Store information with JSON 
# First step for making JSON file is import json in the first line of program
# After that make file that name of it is "documents.json"
# JSON is format of storing and send and get information not data type. 

with open("documents.json", "w") as file:
    json.dump(documents, file, indent=4)

# json.dump = convert python data to json format and store in a file.
# W means write and open the file for writing 
# with open() for opening and managing file 
# Using with open() doesn't need to say close the program at the end 
# "r"	Read – خواندن.
# "w"	Write – نوشتن و جایگزینی.
# "a"	Append – اضافه کردن به انتهای فایل.
# "x"	ساخت فایل جدید؛ اگر وجود داشته باشد خطا می‌دهد.
# json.dump has two arguman : the first arguman is information that we want to store-
# the second one is destination of file that information should write in it. 
# in this project : the first arguman : List of Python, 
# the second one is : documents.json
# as file = file as a variable. 
# in w mode if file is not empty, last content is removed and the new content is replace. 
# when we write indent = 4 it makes the Json Foemat is more readable and make each documents seperated as a dictionary. 
# we write print command below for undrestanding terminal run without any error. 
#print("JSON file created successfully!")

# Read from json file and convert it to python format 
# loaded_documents, read json file and and convert it to python format of that data. it means in our dataset because the format-
# of data is list of dictionary so output of loaded documents in list of dictionary too.
# print(type(loaded_documents)) is class list. 
# and we have print(type(loaded_documents[0])) the output is <class 'dict'>
# loaded_documents[0]["name"] menas in first dictionary, return value of key "name".  
with open("documents.json", "r") as file:
    loaded_documents = json.load(file)

#print(loaded_documents)
#print(type(loaded_documents))
#print(loaded_documents[0]["name"])
#print(loaded_documents[3]["content"])

# json.dump() : python -> json file
# json_load() : json file -> python
# dump and load work with file  BUT LOADS AND DUMPS work with string of json. 

# We want to find documents which their word_count is more than 8. 
#
#
#

filtered_documents =[]
with open("documents.json","r") as file:
    loaded_documents = json.load(file)
for doc in loaded_documents:
    if doc["word_count"] > 8 :
       filtered_documents.append(doc)

for doc in filtered_documents:
    print(doc["name"], doc["word_count"])
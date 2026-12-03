# Assignment 1 - Question 5
import keyword
valid = ["name", "_age", "total_marks", "Student1", "__init__"]
invalid = ["1name", "my-name", "total marks", "class", "@email"]
for i in valid + invalid:
    ok = i.isidentifier() and not keyword.iskeyword(i)
    print(f"{i!r:15} -> {'Valid' if ok else 'Invalid'}")
# Examples of invalid identifiers: 1name (starts with digit), my-name (hyphen),
# total marks (space), class (keyword), @email (special character)

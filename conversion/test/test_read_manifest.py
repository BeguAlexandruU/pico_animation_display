import re

# Input text (you can also load it from a file)
with open("manifest.txt", "r", encoding="utf-8") as f:
        data = f.read()

# Use regex to extract all "Name:" fields
names = re.findall(r'^Name:\s*(.+)$', data, re.MULTILINE)

# Print the array
print(names)

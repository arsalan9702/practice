import re

text = """
Patient Name: Rahul Sharma
Appointment Date: 12/05/2026
Phone: 9876543210
Diagnosis: Fever and cough
"""

replacements=[]

def replace_and_track(pattern, placeholder, label, text):
    matches = re.findall(pattern, text)

    for match in matches:
        replacements.append([match, placeholder, label])

    text = re.sub(pattern, placeholder, text)

    return text

text = replace_and_track(
    r'Patient Name:\s*[A-Za-z ]+',
    '<NAME>',
    'NAME',
    text
)

text = replace_and_track(
    r'\d{2}/\d{2}/\d{4}',
    '<DATE>',
    'DATE',
    text
)

text = replace_and_track(
    r'\d{10}',
    '*********',
    'PHONE NUMBER',
    text
)

print(text)

print(replacements)
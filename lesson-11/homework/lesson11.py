1. # Avval vertual environmentni yaratamiz:
# python -m venv my_env

# Keyin virtual environmentni ishga tushiramiz:
# my_env\Scripts\activate

#  endi paketlarni o'rnatamiz:
# pip install requests
# pip install numpy
# pip install pandas      

# o'rnatilgan paketlarni ko'rish uchun:
# pip list


2. # math_operations.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

# bu model 4 amalni bajarishga mo'ljallangan

# string_utils.py

def reverse_string(text):
    return text[::-1]

def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for i in text:
        if i in vowels:
            count += 1
    return count

# bu model matnni teskari qilish va unli harflarni sanash uchun mo'ljallangan

import math_operations
import string_utils

print(math_operations.add(5, 3))    
print(string_utils.reverse_string("Python")) 

3. # geometry/circle.py
import math

def calculate_area(radius):
    return math.pi * radius ** 2

def calculate_circumference(radius):
    return 2 * math.pi * radius
# Bu modul doiraning yuzasi va perimetrini hisoblash uchun mo'ljallangan

from geometry.circle import calculate_area, calculate_circumference

print(calculate_area(5))           
print(calculate_circumference(5))  

# file_operations/file_reader.py

def read_file(file_path):
    with open(file_path, "r") as f:
        return f.read()
# Bu modul faylni o'qish uchun mo'ljallangan

# file_operations/file_writer.py

def write_file(file_path, content):
    with open(file_path, "w") as f:
        f.write(content)
# Bu modul faylga yozish uchun mo'ljallangan

from file_operations.file_reader import read_file
from file_operations.file_writer import write_file

write_file("test.txt", "Hello World!")
print(read_file("test.txt")) 

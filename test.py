#!/usr/bin/python3
from shrt62 import Generator


hashing_util = Generator()

for i in range(5):
   
    unique_id = hashing_util.generate()
    print(f"Generated unique ID: {unique_id}")
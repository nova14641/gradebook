#creating a function to read the csv and return a dictionary with the names as keys and a list of 
#integer marks as values 
#first read the commented out one

# import csv
# def load_data_students():
#     data = {}
#     with open('data/students.csv' , 'r' , newline = '') as csvfile:
#         csvreader = csv.reader(csvfile)
#         next(csvreader)
#         for row in csvreader:
#             l=[]
#             for ele in row[1:]:
#                 l.append(int(ele))
#             data[row[0]] = l
#         return data 

#clearly there's a flaw: we can only find students.csv if we run everything while standing in gradebook
#instead we can use the __file__ variable storing the file's locating

import csv
from pathlib import Path

def load_data_students():
    data = {}
    data_file = (Path(__file__).parent)/'data'/'students.csv'
    with open(data_file , 'r' , newline = '') as csvfile:
        csvreader = csv.reader(csvfile)
        next(csvreader)
        for row in csvreader:
            l=[]
            for ele in row[1:]:
                l.append(int(ele))
            data[row[0]] = l
        return data 
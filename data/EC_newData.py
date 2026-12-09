import pandas as pd
from EC_file import File
import time

# Function Used

def normalize_the_list(line):
    line_list = line.split(',')

    for i in range(len(line_list)):
        line_list[i] = line_list[i].replace('"', "")

    return line_list

def is_this_line_a_header(line_list):
    checker = ["TOA5", "TIMESTAMP", "TS"]
    first_element = line_list[0]

    if first_element in checker:
        return True
    else: 
        return False

def is_the_first_line_newline(line):

    if line == "\n":
        return True
    else: 
        return False

def is_end_of_the_file(line):
    if line == "":
        return True
    else:
        return False

def specific_data(list, number):
    requested_information = list[number-1]
    return requested_information

class NewData:

    def __init__(self, file):
        self.file = file
        self.data_list = []
        self.records = []
        self.data = pd.DataFrame(columns=["TIMESTAMP", "RECORD", "Temp_Ar", "Humid_Ar", "Ponto_Orvalho_act", "Press_Ar", "Vento_avg", "Dir_Vento_act", "Intens_Chuva", "Chuva_Diff", "Chuva_Diff_Tot"])

    def process_new_data(self):
        while True:
            line = self.file.read_line()
            line_list = normalize_the_list(line)

            # Verification
            if is_this_line_a_header(line_list):
                continue

            if is_the_first_line_newline(line):
                continue

            if is_end_of_the_file(line):
                break

            # Adding the line in list
            self.data_list.append(line_list)

            # Adding the recordings in list
            record = specific_data(line_list, 2)
            self.records.append(record)

    def convert_to_a_dataframe(self):
        self.data = pd.DataFrame(self.data_list, columns=self.data.columns)

    def get_the_records(self):
        return self.records
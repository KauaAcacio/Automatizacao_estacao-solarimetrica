import pandas as pd
from imports.file import File
import time

from pathlib import Path
import sys

path_to_folder_service = Path(__file__).resolve().parent.parent / "service"
sys.path.append(str(path_to_folder_service))
from newDataService import NewDataService

class NewData:

    def __init__(self):
        self.EC_data_list = []
        self.ESP_data_list = []
        self.PIR_data_list = []

        self.EC_records = []
        self.ESP_records = []
        self.PIR_records = []


    def process_new_data(self, type, file):
        while True:
            line = file.read_line()
            line_list = NewDataService.normalize_the_list(line)

            # Verification
            if NewDataService.is_this_line_a_header(line_list):
                continue

            if NewDataService.is_the_first_line_newline(line):
                continue

            if NewDataService.is_end_of_the_file(line):
                break

            # Adding the line in list and recordings in list

            record = NewDataService.specific_data(line_list, 2)

            match type:

                case "EC":
                    self.EC_data_list.append(line_list)
                    self.EC_records.append(record)

                case "ESP":
                    self.ESP_data_list.append(line_list)
                    self.ESP_records.append(record)

                case "PIR":
                    self.PIR_data_list.append(line_list)
                    self.PIR_records.append(record)

    def convert_to_a_dataframe(self):
        self.data = pd.DataFrame(self.data_list, columns=self.data.columns)

    def get_the_records(self, type):

        match type:
        
            case "EC":
                return self.EC_records
        
            case "ESP":
                return self.ESP_records
        
            case "PIR":
                self.PIR_records
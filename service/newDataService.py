class NewDataService:

    @staticmethod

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

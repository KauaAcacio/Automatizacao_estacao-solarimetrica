class File:

    # Constructor method
    def __init__(self, file_path):
        self.file_path = file_path
        self.file_pointer = None

    def open_file(self):
        file_pointer = open(self.file_path, "r", encoding="utf-8")
        self.file_pointer = file_pointer

    def close_file(self):
        if self.file_pointer is not None:
            self.file_pointer.close()
            self.file_pointer = None

    def read_line(self):
        linha = self.file_pointer.readline()
        return linha
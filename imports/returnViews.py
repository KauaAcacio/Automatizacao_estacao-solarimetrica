from newData import NewData

class ReturnViews:

    def __init__(self, newData):
        self.newData = newData

    def feedback_on_completion_of_process(self):
        list_of_records = self.newData.get_the_records()

        if len(list_of_records) == 0:
            print("Não há nenhuma nova atualização")
            return
        else:
            print("As gravações processadas são: ", list_of_records)
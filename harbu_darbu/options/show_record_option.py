from harbu_darbu.options.option import Option
from harbu_darbu.database.database import Database


class ShowRecordOption(Option):
    def __init__(self, database: Database):
        super().__init__("Show Record")
        self.database = database
    
    def execute_option(self) -> None:
        record_id = input(f"Enter {self.database.get_name()} ID to show: ")
        record = self.database.get(record_id)
        if record:
            print(record.detailed_to_string())
        else:
            print("Record not found!")

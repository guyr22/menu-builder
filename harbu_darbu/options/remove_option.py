from harbu_darbu.options.option import Option
from harbu_darbu.database.database import Database


class RemoveOption(Option):
    def __init__(self, database: Database):
        super().__init__("Remove Record")
        self.database = database
    
    def execute_option(self) -> None:
        record_id = input(f"Enter {self.database.get_name()} ID to remove: ")
        if self.database.remove(record_id):
            print("Record removed successfully!")
        else:
            print("Record not found!")

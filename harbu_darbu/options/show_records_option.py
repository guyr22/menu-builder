from harbu_darbu.options.option import Option
from harbu_darbu.database.database import Database


class ShowRecordsOption(Option):
    def __init__(self, database: Database):
        super().__init__("Show All Records")
        self.database = database
    
    def execute_option(self) -> None:
        records = self.database.get_all_records()
        if records:
            print(f"\nAll {self.database.get_name()}:")
            for record in records:
                print(f"  {record}")
        else:
            print(f"No {self.database.get_name()} found.")

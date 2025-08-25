from harbu_darbu.options.option import Option
from harbu_darbu.database.database import Database


class WarModeOption(Option):
    def __init__(self, assassination_attempt_database: Database):
        super().__init__("War Mode")
        self.assassination_attempt_database = assassination_attempt_database
    
    def execute_option(self) -> None:
        print("WAR MODE ACTIVATED!")
        print("All targets are now fair game...")
        # Implementation would include war mode logic

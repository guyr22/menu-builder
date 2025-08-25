import uuid
from harbu_darbu.options.option import Option
from harbu_darbu.database.database import Database
from harbu_darbu.models.target import Target
from harbu_darbu.assassins.responsible_group import ResponsibleGroup
from harbu_darbu.models.assassination_attempt import AssassinationAttempt


class AttemptAssassinationOption(Option):
    def __init__(self, target_database: Database, assassination_attempt_database: Database):
        super().__init__("Attempt Assassination")
        self.target_database = target_database
        self.assassination_attempt_database = assassination_attempt_database
    
    def execute_option(self) -> None:
        print("Attempting assassination...")
        target_id = input("Enter target ID: ")
        target = self.target_database.get(target_id)
        
        if not target:
            print("Target not found!")
            return
        
        print(f"Target: {target.get_name()}")
        group_input = input("Select responsible group (13/7): ")
        
        if group_input == "13":
            responsible_group = ResponsibleGroup.SHAYETET_13
        else:
            responsible_group = ResponsibleGroup.SHAYETET_7
        
        success = input("Was the attempt successful? (y/n): ").lower() == 'y'
        
        attempt_id = str(uuid.uuid4())
        attempt = AssassinationAttempt(attempt_id, responsible_group, target, success)
        self.assassination_attempt_database.add(attempt)
        
        status = "SUCCESSFUL" if success else "FAILED"
        print(f"Assassination attempt {status} and recorded!")

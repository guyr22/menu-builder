import uuid
from harbu_darbu.options.option import Option
from harbu_darbu.database.database import Database
from harbu_darbu.models.gender import Gender
from harbu_darbu.models.target import Target


class AddTargetOption(Option):
    def __init__(self, target_database: Database):
        super().__init__("Add Target")
        self.target_database = target_database
    
    def execute_option(self) -> None:
        print("Adding new target...")
        # Simple implementation - in real app would get user input
        target_id = str(uuid.uuid4())
        name = input("Enter target name: ")
        age = int(input("Enter target age: "))
        gender_input = input("Enter gender (male/female/other): ").lower()
        
        if gender_input == "male":
            gender = Gender.MALE
        elif gender_input == "female":
            gender = Gender.FEMALE
        else:
            gender = Gender.OTHER
        
        target = Target(target_id, name, age, gender)
        self.target_database.add(target)
        print(f"Target {name} added successfully!")

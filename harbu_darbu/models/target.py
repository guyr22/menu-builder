from harbu_darbu.models.record import Record
from harbu_darbu.models.gender import Gender


class Target(Record):
    def __init__(self, target_id: str, name: str, age: int, gender: Gender):
        super().__init__(target_id)
        self.name = name
        self.age = age
        self.gender = gender
    
    def get_name(self) -> str:
        return self.name
    
    def set_name(self, name: str) -> None:
        self.name = name
    
    def get_age(self) -> int:
        return self.age
    
    def set_age(self, age: int) -> None:
        self.age = age
    
    def get_gender(self) -> Gender:
        return self.gender
    
    def set_gender(self, gender: Gender) -> None:
        self.gender = gender
    
    def __str__(self) -> str:
        return f"Target(id: {self.record_id}, name: {self.name})"
    
    def detailed_to_string(self) -> str:
        return f"Target(id: {self.record_id}, name: {self.name}, age: {self.age}, gender: {self.gender.value})"

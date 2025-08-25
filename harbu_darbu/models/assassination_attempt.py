from harbu_darbu.models.record import Record
from harbu_darbu.models.target import Target
from harbu_darbu.assassins.responsible_group import ResponsibleGroup


class AssassinationAttempt(Record):
    def __init__(self, attempt_id: str, responsible_group: ResponsibleGroup, target: Target, is_successful: bool):
        super().__init__(attempt_id)
        self.responsible_group = responsible_group
        self.target = target
        self.is_successful = is_successful
    
    def get_responsible_group(self) -> ResponsibleGroup:
        return self.responsible_group
    
    def get_target(self) -> Target:
        return self.target
    
    def is_successful(self) -> bool:
        return self.is_successful
    
    def __str__(self) -> str:
        return f"AssassinationAttempt(id: {self.record_id}, isSuccessful: {self.is_successful}, responsibleGroup: {self.responsible_group.value})"
    
    def detailed_to_string(self) -> str:
        return f"{self} {self.target.detailed_to_string()}"

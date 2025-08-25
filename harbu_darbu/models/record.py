from abc import ABC, abstractmethod


class Record(ABC):
    def __init__(self, record_id: str):
        self.record_id = record_id
    
    def get_id(self) -> str:
        return self.record_id
    
    @abstractmethod
    def __str__(self) -> str:
        pass
    
    @abstractmethod
    def detailed_to_string(self) -> str:
        pass

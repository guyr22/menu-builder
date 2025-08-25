from abc import ABC, abstractmethod


class Option(ABC):
    def __init__(self, description: str):
        self.description = description
    
    def get_description(self) -> str:
        return self.description
    
    @abstractmethod
    def execute_option(self) -> None:
        pass

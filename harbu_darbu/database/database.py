from abc import ABC, abstractmethod
from typing import List, Optional
from harbu_darbu.models.record import Record


class Database(ABC):
    @abstractmethod
    def get_name(self) -> str:
        pass
    
    @abstractmethod
    def add(self, record: Record) -> None:
        pass
    
    @abstractmethod
    def remove(self, record_id: str) -> bool:
        pass
    
    @abstractmethod
    def get(self, record_id: str) -> Optional[Record]:
        pass
    
    @abstractmethod
    def size(self) -> int:
        pass
    
    @abstractmethod
    def get_all_records(self) -> List[Record]:
        pass

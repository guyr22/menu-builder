from typing import Dict
from harbu_darbu.models.record import Record


class MapDatabase:
    def __init__(self, data: Dict[str, Record], name: str):
        self.data = data
        self.name = name
    
    def get_name(self) -> str:
        return self.name
    
    def add(self, record: Record) -> None:
        self.data[record.get_id()] = record
    
    def remove(self, record_id: str) -> bool:
        return self.data.pop(record_id, None) is not None
    
    def get(self, record_id: str):
        return self.data.get(record_id)
    
    def size(self) -> int:
        return len(self.data)
    
    def get_all_records(self):
        return list(self.data.values())

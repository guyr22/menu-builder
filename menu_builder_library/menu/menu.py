from typing import List
from ..options.option import Option


class Menu:
    def __init__(self, title: str, menu_type: str = "numerical"):
        self.title = title
        self.menu_type = menu_type
        self.options: List[Option] = []
    
    def add_option(self, option: Option) -> None:
        self.options.append(option)
    
    def get_title(self) -> str:
        return self.title
    
    def get_options(self) -> List[Option]:
        return self.options

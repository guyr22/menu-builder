from .menu import Menu


class TextMenu(Menu):
    def __init__(self, title: str):
        super().__init__(title)
        self.option_mapper = {}
        self._initialize_option_mapper()
    
    def show_option_menu(self) -> None:
        print(f"{self.title}:")
        for message in self.option_mapper.keys():
            print(f"   {message}")
    
    def pick_option(self) -> int:
        while True:
            user_input = input("Enter option text: ").strip()
            if user_input in self.option_mapper:
                return self.option_mapper[user_input]
            print("Option does not exist, try again!")
    
    def add_option(self, option):
        super().add_option(option)
        self._initialize_option_mapper()
    
    def _initialize_option_mapper(self):
        self.option_mapper = {}
        for i, option in enumerate(self.options):
            self.option_mapper[option.get_description()] = i

from .menu import Menu


class NumericalMenu(Menu):
    def __init__(self, title: str):
        super().__init__(title)
    
    def show_option_menu(self) -> None:
        print(f"{self.title}:")
        for i, option in enumerate(self.options):
            print(f"  {i} - {option.get_description()}")
    
    def pick_option(self) -> int:
        while True:
            try:
                return int(input("Enter option number: "))
            except ValueError:
                print("Received input that is not a number, try again")

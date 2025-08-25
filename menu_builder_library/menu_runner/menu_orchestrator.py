from menu_builder_library.menu.menu import Menu


class MenuOrchestrator:
    def __init__(self, root_menu: Menu):
        self.root_menu = root_menu
        self.current_menu = root_menu
    
    def set_current_menu(self, menu: Menu) -> None:
        self.current_menu = menu
    
    def get_current_menu(self) -> Menu:
        return self.current_menu
    
    def get_root_menu(self) -> Menu:
        return self.root_menu

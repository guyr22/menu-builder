from menu_builder_library.options.option import Option
from menu_builder_library.menu.menu import Menu
from menu_builder_library.menu_runner.menu_orchestrator import MenuOrchestrator


class NavigateMenuOption(Option):
    def __init__(self, target_menu: Menu, menu_orchestrator: MenuOrchestrator):
        super().__init__(f"Go to {target_menu.get_title()}")
        self.target_menu = target_menu
        self.menu_orchestrator = menu_orchestrator
    
    def execute_option(self) -> None:
        # In a real implementation, this would navigate to the target menu
        print(f"Navigating to {self.target_menu.get_title()}")
        self.menu_orchestrator.set_current_menu(self.target_menu)

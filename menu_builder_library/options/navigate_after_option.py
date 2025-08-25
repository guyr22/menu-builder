from menu_builder_library.options.option import Option
from menu_builder_library.menu.menu import Menu
from menu_builder_library.menu_runner.menu_orchestrator import MenuOrchestrator


class NavigateAfterOption(Option):
    def __init__(self, target_menu: Menu, menu_orchestrator: MenuOrchestrator, option: Option):
        super().__init__(f"Execute and return to {target_menu.get_title()}")
        self.target_menu = target_menu
        self.menu_orchestrator = menu_orchestrator
        self.option = option
    
    def execute_option(self) -> None:
        self.option.execute_option()
        # Navigate to the target menu after executing the option
        print(f"Returning to {self.target_menu.get_title()}")
        self.menu_orchestrator.set_current_menu(self.target_menu)

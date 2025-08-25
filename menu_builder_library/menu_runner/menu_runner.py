from menu_builder_library.menu.menu import Menu
from menu_builder_library.menu_runner.menu_orchestrator import MenuOrchestrator


class MenuRunner:
    def __init__(self, root_menu: Menu, menu_orchestrator: MenuOrchestrator):
        self.root_menu = root_menu
        self.menu_orchestrator = menu_orchestrator
    
    def run_menu(self):
        while True:
            current_menu = self.menu_orchestrator.get_current_menu()
            print(f"\n=== {current_menu.get_title()} ===")
            for i, option in enumerate(current_menu.get_options(), 1):
                print(f"{i}. {option.get_description()}")
            
            try:
                choice = int(input("Select option: ")) - 1
                if 0 <= choice < len(current_menu.get_options()):
                    current_menu.get_options()[choice].execute_option()
                else:
                    print("Invalid choice!")
            except ValueError:
                print("Please enter a valid number!")

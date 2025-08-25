from menu_builder_library.menu.menu import Menu
from menu_builder_library.menu_runner.menu_orchestrator import MenuOrchestrator
from menu_builder_library.menu_runner.menu_runner import MenuRunner
from menu_builder_library.options.exit_option import ExitOption
from menu_builder_library.options.navigate_after_option import NavigateAfterOption
from menu_builder_library.options.navigate_menu_option import NavigateMenuOption


class MenuBuilder:
    def __init__(self, menu: Menu):
        self.menu = menu
        self.root_menu = None
        self.menu_orchestrator = None
    
    @classmethod
    def root_builder(cls, menu: Menu):
        instance = cls(menu)
        instance.root_menu = menu
        instance.menu_orchestrator = MenuOrchestrator(menu)
        return instance
    
    @classmethod
    def builder(cls, menu: Menu, root_menu=None, menu_orchestrator=None):
        instance = cls(menu)
        instance.root_menu = root_menu
        instance.menu_orchestrator = menu_orchestrator
        return instance
    
    def add_option(self, option):
        self.menu.add_option(option)
        return self
    
    def add_menu(self, submenu: Menu):
        self.add_option(NavigateMenuOption(submenu, self.menu_orchestrator))
        return self
    
    def add_instant_back_to_root_option(self, option):
        if self.root_menu is None:
            raise ValueError("Cannot add instant back to root option: root_menu not set")
        self.add_option(NavigateAfterOption(self.root_menu, self.menu_orchestrator, option))
        return self
    
    def add_exit(self):
        self.menu.add_option(ExitOption())
        return self
    
    def build(self):
        return self.menu
    
    def root_build(self):
        return MenuRunner(self.root_menu, self.menu_orchestrator)

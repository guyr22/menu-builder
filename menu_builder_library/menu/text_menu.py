from menu_builder_library.menu.menu import Menu


class TextMenu(Menu):
    def __init__(self, title: str):
        super().__init__(title, "text")

from harbu_darbu.options.option import Option


class ExitOption(Option):
    def __init__(self):
        super().__init__("Exit")
    
    def execute_option(self) -> None:
        print("Exiting...")
        exit(0)

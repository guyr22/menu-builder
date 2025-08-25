from harbu_darbu.options.option import Option


class PrintSongOption(Option):
    def __init__(self):
        super().__init__("What is your favorite line in harbu darbu?")
    
    def execute_option(self) -> None:
        line = "כל כאלב ביג' יומו"
        print(line)

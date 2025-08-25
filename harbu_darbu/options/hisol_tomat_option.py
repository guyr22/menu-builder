from .option import Option


class HisolTomatOption(Option):
    def __init__(self):
        super().__init__("Hisol Tomat")
    
    def execute_option(self) -> None:
        print("Hisol Tomat - Special operation mode activated!")
        # Implementation would include special operation logic

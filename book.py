class Book:
    def __init__(self, title: str, page_count: int):
        self.title = title
        self._page_count = None  # Internal variable for property tracking
        self.page_count = page_count  # Triggers the setter validation

    @property
    def page_count(self):
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        print("Flipping the page... wow, you read fast!")
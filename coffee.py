class Coffee:
    def __init__(self, size, price):
        self._size = None
        self.size = size  # Routes through the setter below
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        # Accepting both standard title-case and raw values to be completely safe
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        print("This coffee is great, here's a tip!")
        self.price += 1
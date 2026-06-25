class DictionaryManager:

    def __init__(self):
        self.dictionary = {}

    def add(self, key, value):
        self.dictionary[key] = value

    def remove(self, key):
        self.dictionary.pop(key)

    def update(self, key, value):
        self.dictionary.update({key: value})

    def get(self, key, default=None):
        return self.dictionary.get(key, default)


def main():

    manager = DictionaryManager()

    # Adding key-value pairs
    manager.add("name", "Sravanthi")
    manager.add("course", "data science with AI")

    print(manager.dictionary)

    # Retrieving value
    print(manager.get("marks", 90))

    # Updating value
    manager.update("name", "Triveni")
    print(manager.dictionary)

    # Removing key-value pair
    manager.remove("course")
    print(manager.dictionary)


main()
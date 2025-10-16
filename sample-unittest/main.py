class App:
    def __init__(self):
        self.data = []

    def addItem(self, item):
        self.data.append(item)

    def deleteItem(self, item):
        try:
            self.data.remove(item)
        except:
            return False

        return True
            
from unittest import TestCase, main
from main import App

class MainTest(TestCase):
    def setUp(self):
        self.app = App()

    # test case
    def test_addItem(self):
        # recreate scenario
        self.app.addItem("test1")

        # validate the outcome
        self.assertIn("test1", self.app.data)

    def test_deleteItem_whenItemFound(self):
        self.app.addItem("test1")
        res = self.app.deleteItem("test1")

        self.assertTrue(res)
    
    def test_deleteItem_whenItemNotFound(self):
        self.app.addItem("test1")
        res = self.app.deleteItem("test2")

        self.assertFalse(res)

if __name__ == "__main__":
    main()
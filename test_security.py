import unittest
from security import execute
class SecurityTests(unittest.TestCase):
    def test_read(self): self.assertEqual(execute('reader','read','public')['status'],'allowed')
    def test_unknown_tool(self): self.assertEqual(execute('reader','shell','public')['status'],'denied')
    def test_private(self): self.assertEqual(execute('reader','read','private')['status'],'denied')
    def test_approval(self):
        self.assertEqual(execute('editor','draft','public')['status'],'denied')
        self.assertEqual(execute('editor','draft','public',True)['status'],'allowed')

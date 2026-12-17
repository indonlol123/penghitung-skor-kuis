import unittest
from main import skor
class T(unittest.TestCase):
    def test_skor(self): self.assertEqual(skor(17,20),(85.0,"A"))
if __name__=="__main__": unittest.main()

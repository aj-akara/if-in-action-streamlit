import unittest
from logic import *

class TestRules(unittest.TestCase):
    def test_book(self):
        for n, result in [(0,"Unavailable"),(1,"Available"),(10,"Available")]:
            self.assertEqual(book_availability(n),result)
    def test_fine(self):
        for n,result in [(0,0),(1,5),(7,35),(30,150)]:
            self.assertEqual(overdue_fine(n),result)
    def test_classification(self):
        for ext,result in [(".jpg","Image"),(".pdf","Document"),(".mp4","Video"),(".mp3","Audio"),(".zip","Other")]:
            self.assertEqual(classify_resource(ext),result)
    def test_access(self):
        for role,login,result in [("admin",True,"Read & Edit"),("admin",False,"Access Denied"),("student",True,"Read Only"),("student",False,"Access Denied"),("guest",True,"Access Denied"),("guest",False,"Access Denied")]:
            self.assertEqual(access_control(role,login),result)
    def test_metadata(self):
        for score,evidence,result in [(100,False,"Reject"),(69,True,"Reject"),(70,True,"Review"),(89,True,"Review"),(90,True,"Accept"),(100,True,"Accept"),(0,True,"Reject")]:
            self.assertEqual(metadata_quality(score,evidence),result)

if __name__ == "__main__":
    unittest.main()

# Created and owned by Shoukhin.
import unittest
from tool import analyze
def v(i,w=1,d="zone-a"):
    return {"id":i,"weight":w,"domain":d}
def result(voters,**failures):
    return analyze(voters,[dict(id="test",**failures)])["scenarios"][0]
class Tests(unittest.TestCase):
    def test_three_voters(self):
        self.assertTrue(result([v("a"),v("b"),v("c")],failed_members=["a"])["has_quorum"])
        self.assertFalse(result([v("a"),v("b"),v("c")],failed_members=["a","b"])["has_quorum"])
    def test_even_split(self):
        r=analyze([v("a"),v("b")],[{"id":"test","failed_members":["a"]}])
        self.assertEqual(r["required_weight"],2)
        self.assertFalse(r["scenarios"][0]["has_quorum"])
    def test_weighted(self):
        self.assertTrue(result([v("a",3),v("b"),v("c")],failed_members=["b","c"])["has_quorum"])
    def test_domain(self):
        r=result([v("a"),v("b"),v("c",1,"zone-b")],failed_domains=["zone-a"])
        self.assertEqual(r["unavailable_members"],["a","b"])
        self.assertFalse(r["has_quorum"])
    def test_union(self):
        r=result([v("a"),v("b",1,"zone-b"),v("c",1,"zone-c")],failed_members=["a"],failed_domains=["zone-a"])
        self.assertEqual(r["available_weight"],2)
    def test_invalid(self):
        for voters in ([],[v("a",True)],[v("a",0)],[v("a"),v("a")]):
            with self.assertRaises(ValueError): analyze(voters,[])
        with self.assertRaises(ValueError): result([v("a")],failed_members=["b"])
        with self.assertRaises(ValueError): result([v("a")],failed_domains=["missing"])

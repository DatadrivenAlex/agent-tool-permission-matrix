import unittest
import math
from app import run

class TestPolicy(unittest.TestCase):
    def test_exact(self):
        self.assertTrue(run({'grants':[{'tool':'read','resources':['a']}],'requests':[{'tool':'read','resource':'a'}]})['decisions'][0]['allowed'])
    def test_default_deny(self):
        self.assertEqual(run({'grants':[],'requests':[{'tool':'read','resource':'a'}]})['denied_count'],1)
    def test_no_prefix(self):
        self.assertFalse(run({'grants':[{'tool':'read','resources':['a']}],'requests':[{'tool':'read','resource':'a/b'}]})['decisions'][0]['allowed'])
    def test_wildcard_literal(self):
        self.assertFalse(run({'grants':[{'tool':'read','resources':['*']}],'requests':[{'tool':'read','resource':'a'}]})['decisions'][0]['allowed'])
    def test_tool_separation(self):
        self.assertEqual(run({'grants':[{'tool':'read','resources':['a']}],'requests':[{'tool':'write','resource':'a'}]})['allowed_count'],0)
    def test_bad_grant(self):
        with self.assertRaises(ValueError): run({'grants':[{'tool':'','resources':['a']}],'requests':[]})

if __name__ == "__main__":
    unittest.main()

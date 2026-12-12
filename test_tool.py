# Created and owned by Shoukhin.
import unittest,json
from tool import audit,pairs
def run(args,name="demo",params=None):
    return audit(dict(tools=[dict(name="demo",parameters={"n":{"type":"integer","required":True},"flag":{"type":"boolean","required":False}} if params is None else params)],call=dict(name=name,arguments=args)))
class Tests(unittest.TestCase):
    def test_valid(self):self.assertTrue(run({"n":1})["passed"])
    def test_missing(self):self.assertEqual(run({})["issues"][0]["code"],"missing_required_argument")
    def test_type(self):self.assertEqual(run({"n":True})["issues"][0]["code"],"wrong_type")
    def test_extra(self):
        r=run({"n":1,"synthetic-private-key":"hidden-value"});self.assertEqual(r["issues"],[{"code":"unexpected_argument"}]);self.assertNotIn("hidden-value",json.dumps(r))
    def test_unknown(self):self.assertEqual(run({},name="other")["issues"],[{"code":"unknown_tool"}])
    def test_optional(self):self.assertTrue(run({"n":1,"flag":False})["passed"])
    def test_number(self):
        p={"x":{"type":"number","required":True}}
        self.assertTrue(run({"x":2.5},params=p)["passed"]);self.assertFalse(run({"x":True},params=p)["passed"]);self.assertFalse(run({"x":float("inf")},params=p)["passed"])
    def test_invalid(self):
        with self.assertRaises(ValueError):run({},params={"x":{"type":"object","required":True}})
        with self.assertRaises(ValueError):json.loads('{"x":1,"x":2}',object_pairs_hook=pairs)

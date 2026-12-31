from unittest import TestCase
from kui import brief,valid,AREAS

class Cases(TestCase):
    def test_routes(self):
        self.assertEqual(len(brief("new",AREAS)[1]),32)
        self.assertIn("M04",brief("feature",["tasks"])[1])
        self.assertIn("M05",brief("feature",["history"])[1])

    def test_fail_closed(self):
        card,_ = brief("fix",["dock"])
        target,_ = brief("fix",["dock"])
        with self.assertRaises(ValueError):
            valid(card,target)
        card.update(build="test",reviewer="sample",device="mock")
        card["design"]=dict.fromkeys(card["design"],"sample")
        for rec in card["records"].values():
            rec.update(result="P",evidence="mock",note="test")
        valid(card,target)
        card["records"].pop("U15")
        with self.assertRaises(ValueError):
            valid(card,target)


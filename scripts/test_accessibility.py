import unittest
from check_accessibility import audit, evaluate_pair, palette_matrix, REQUIRED
from select_palette import select

class AccessibilityTests(unittest.TestCase):
    def test_text_threshold(self):
        self.assertTrue(evaluate_pair("#767676","#FFFFFF")["passes"])
        self.assertFalse(evaluate_pair("#777777","#FFFFFF")["passes"])
        self.assertTrue(evaluate_pair("#777777","#FFFFFF",font_px=24)["passes"])
        self.assertTrue(evaluate_pair("#777777","#FFFFFF",font_px=19,bold=True)["passes"])
        self.assertFalse(evaluate_pair("#777777","#FFFFFF",font_px=18,bold=True)["passes"])
        self.assertFalse(evaluate_pair("#777777","#FFFFFF",font_px=23.99)["passes"])
    def test_graphics(self):
        self.assertFalse(evaluate_pair("#AAAAAA","#FFFFFF",kind="graphic")["passes"])
        self.assertTrue(evaluate_pair("#767676","#FFFFFF",kind="graphic")["passes"])
    def test_pair_matrix(self):
        r=select(explicit=["#2148B8","#C65F38"])["selected"]
        self.assertEqual(len(r["contrast_pairs"]),3)
        self.assertTrue(any(not p["normal_text_aa"] for p in r["contrast_pairs"]))
        self.assertEqual(select(explicit=["#FFFFFF"])["selected"]["accessibility_status"],"requires_remediation")
    def test_actual_multiple_backgrounds(self):
        m={"medium":"digital","elements":[{"id":"headline","foreground":"#000000","backgrounds":["#FFFFFF","#30343A"]}]}
        self.assertEqual(audit(m)["status"],"fail")
        m["elements"][0]["backgrounds"]=[]
        self.assertEqual(audit(m)["status"],"pending")
    def test_review_not_certification(self):
        m={"medium":"both","elements":[{"id":"text","foreground":"#000000","backgrounds":["#FFFFFF"]}]}
        self.assertEqual(audit(m)["status"],"pending")
        m["review"]={k:{"status":"pass","evidence":"Checked"} for group in REQUIRED.values() for k in group}
        self.assertEqual(audit(m)["status"],"reviewed")
        m["review"]["color_independent_meaning"]={"status":"fail","evidence":"Only hue encodes meaning"}
        self.assertEqual(audit(m)["status"],"fail")
        m["review"]["color_independent_meaning"]={"status":"not_applicable","evidence":"Waived"}
        self.assertEqual(audit(m)["status"],"pending")
    def test_malformed(self):
        with self.assertRaises(ValueError): evaluate_pair("red","#FFFFFF")
        with self.assertRaises(ValueError): evaluate_pair("#000000","#FFFFFF",font_px=-1)
        with self.assertRaises(ValueError): audit({"medium":"unknown"})

if __name__=="__main__":
    unittest.main()

import unittest
from select_palette import select, contrast, CATALOG

class PaletteTests(unittest.TestCase):
    def test_cross_subject(self):
        cases=[
            (["night","cinematic","quiet"],"palette_aubergine_powder_blue"),
            (["technical","electronic","energetic"],"palette_electric_blue_carbon"),
            (["organic","natural","folk"],"palette_forest_terracotta"),
            (["warm","mature","jazz"],"palette_oxblood_terracotta"),
            (["active","movement","urban"],"palette_ultramarine_safety_orange"),
            (["informative","neutral","research"],"palette_charcoal_powder_blue"),
            (["assertive","civic","exhibition"],"palette_charcoal_signal_red"),
            (["warm","market","festive"],"palette_tangerine_slate_blue"),
            (["reflective","observational","quiet"],"palette_mint_charcoal"),
            (["travel","warm","cool"],"palette_cobalt_terracotta"),
        ]
        chosen=[]
        for tags,expected in cases:
            with self.subTest(tags=tags):
                r=select(tags)
                self.assertEqual(r["selected"]["palette_id"],expected)
                self.assertEqual(r,select(tags))
                self.assertTrue(r["selected"]["passes_text_contrast"])
                self.assertIsNotNone(r["alternative"])
                chosen.append(r["selected"]["palette_id"])
        self.assertEqual(len(set(chosen)),len(cases))
        self.assertEqual(chosen.count("palette_cobalt_terracotta"),1)
    def test_exact_and_custom(self):
        for colors in [["#2148B8","#C65F38"],["#3A104D"],["#FFFFFF"]]:
            r=select(["organic"],explicit=colors)
            self.assertEqual(set(r["selected"]["ink_hexes"]),set(colors))
        self.assertIsNotNone(select(explicit=["#FFFFFF"])["warning"])
        with self.assertRaises(ValueError): select(explicit=["#112233","#445566","#778899"])
    def test_unspecified_and_family(self):
        self.assertEqual(select()["selected"]["palette_id"],"palette_charcoal_powder_blue")
        self.assertEqual(select(["portrait"],mode="one")["selected"]["palette_id"],"palette_charcoal")
        self.assertEqual(select(["youth","movement"],family="blue")["selected"]["palette_id"],"palette_royal_blue")
        self.assertEqual(select(["botanical","ecology"],family="green")["selected"]["palette_id"],"palette_forest_green")
    def test_contrast(self):
        self.assertAlmostEqual(contrast("#000000","#FFFFFF"),21)
        self.assertNotIn("palette_id",CATALOG["defaults"])

if __name__=="__main__": unittest.main()

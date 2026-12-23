"""Ohtuvarasto Testeja."""

import unittest
from varasto import Varasto

class TestVarasto(unittest.TestCase):
    """Testaa Varasto-luokan toimintaa."""

    def setUp(self):
        """Alustaa testejä varten tyhjän varaston."""
        self.varasto = Varasto(10)

    def test_konstruktori_luo_tyhjan_varaston(self):
        """Testaa, että uuden varaston saldo on nolla."""
        # https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertAlmostEqual
        self.assertAlmostEqual(self.varasto.saldo, 0)

    def test_uudella_varastolla_oikea_tilavuus(self):
        """Testaa uuden varaston tilavuuden."""
        self.assertAlmostEqual(self.varasto.tilavuus, 10)

    def test_lisays_lisaa_saldoa(self):
        """Testaa, että varastoon lisääminen kasvattaa saldoa."""
        self.varasto.lisaa_varastoon(8)

        self.assertAlmostEqual(self.varasto.saldo, 8)

    def test_lisays_lisaa_pienentaa_vapaata_tilaa(self):
        """Testaa, että lisääminen pienentää vapaata tilaa."""
        self.varasto.lisaa_varastoon(8)

        # vapaata tilaa pitäisi vielä olla tilavuus-lisättävä määrä eli 2
        self.assertAlmostEqual(self.varasto.paljonko_mahtuu(), 2)

    def test_ottaminen_palauttaa_oikean_maaran(self):
        """Testaa, että varastosta ottaminen palauttaa otetun määrän."""
        self.varasto.lisaa_varastoon(8)

        saatu_maara = self.varasto.ota_varastosta(2)

        self.assertAlmostEqual(saatu_maara, 2)

    def test_ottaminen_lisaa_tilaa(self):
        """Testaa, että varastosta ottaminen kasvattaa vapaata tilaa."""
        self.varasto.lisaa_varastoon(8)

        self.varasto.ota_varastosta(2)

        # varastossa pitäisi olla tilaa 10 - 8 + 2 eli 4
        self.assertAlmostEqual(self.varasto.paljonko_mahtuu(), 4)

    def test_ottaminen_liian_paljon(self):
        """Testaa, että saldon ylittävästä pyynnöstä otetaan vain saldo."""
        self.varasto.lisaa_varastoon(8)

        saatu_maara = self.varasto.ota_varastosta(10)

        self.assertAlmostEqual(saatu_maara, 8)

    def test_lisays_lisaa_liikaa(self):
        """Testaa, että ylimääräinen lisäys täyttää varaston."""
        self.varasto.lisaa_varastoon(8)

        self.varasto.lisaa_varastoon(8)

        self.assertAlmostEqual(self.varasto.paljonko_mahtuu(), 0)

    def test_lisays_lisaa_negat_maara(self):
        """Testaa, että negatiivista määrää ei lisätä varastoon."""
        self.varasto.lisaa_varastoon(8)

        self.varasto.lisaa_varastoon(-8)

        self.assertAlmostEqual(self.varasto.paljonko_mahtuu(), 2)

    def test_konstruktori_luo_negatiivisen_tilavuuden(self):
        """Testaa negatiivisen tilavuuden käsittelyn konstruktorissa."""
        oma_varasto = Varasto(-10)

        self.assertAlmostEqual(oma_varasto.paljonko_mahtuu(), 10)

    def test_konstruktori_luo_negatiivisen_saldon(self):
        """Testaa negatiivisen alkusaldon käsittelyn konstruktorissa."""
        oma_varasto = Varasto(10, -5)

        self.assertAlmostEqual(oma_varasto.paljonko_mahtuu(), 10)

    def test_ottaminen_negatiivinen_maara(self):
        """Testaa, ettei negatiivisen määrän ottaminen muuta saldoa."""
        self.varasto.ota_varastosta(-5)

        self.assertAlmostEqual(self.varasto.paljonko_mahtuu(), 10)

    def test_str_funktio_toimii_oikein(self):
        """Testaa varaston merkkijonoesityksen."""
        mjono = f"saldo = {0}, vielä tilaa {10}"
        self.assertEqual(str(self.varasto), mjono)

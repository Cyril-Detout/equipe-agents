import sys
import tempfile
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
import gardien  # noqa: E402


class Exemples(unittest.TestCase):
    def test_exemple_sain_passe(self):
        self.assertEqual(gardien.main(["gardien", str(RACINE / "exemples/sain")]), 0)

    def test_exemple_casse_declenche_chaque_controle(self):
        resultats = gardien.controler(RACINE / "exemples/casse")
        self.assertEqual([nom for nom, soucis in resultats.items() if not soucis], [])

    def test_dossier_absent(self):
        self.assertEqual(gardien.main(["gardien", "nulle-part"]), 2)


class Regles(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.base = Path(dossier.name)
        (self.base / "agents").mkdir()
        (self.base / "relais").mkdir()

    def ecrire(self, nom, texte):
        (self.base / nom).write_text(texte, encoding="utf-8")

    def test_lien_web_ignore(self):
        self.ecrire("a.md", "[site](https://example.com) [mail](mailto:a@example.com)")
        self.assertEqual(gardien.liens_morts(self.base), [])

    def test_rubrique_vide_refusee(self):
        self.ecrire("agents/x.md", "## Rôle\nTester\n\n## Outils\nAucun\n\n## Limites\n")
        self.assertEqual(len(gardien.agents_sans_limites(self.base)), 1)

    def test_tache_ouverte_sans_preuve_acceptee(self):
        self.ecrire("TACHES.md", "- [ ] À faire")
        self.assertEqual(gardien.fait_sans_preuve(self.base), [])

    def test_etat_a_la_limite(self):
        self.ecrire("ETAT.md", "x" * gardien.LIGNE_MAX)
        self.assertEqual(gardien.etat_trop_long(self.base), [])
        self.ecrire("ETAT.md", "x" * (gardien.LIGNE_MAX + 1))
        self.assertEqual(len(gardien.etat_trop_long(self.base)), 1)

    def test_relais_vers_humain_accepte(self):
        self.ecrire("relais/1.md", "de : humain\na : humain\nstatut : traite")
        self.assertEqual(gardien.relais_incomplets(self.base), [])


if __name__ == "__main__":
    unittest.main()

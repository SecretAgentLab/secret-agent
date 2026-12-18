"""Essais locaux : aucun appel réel ni accès au journal de production."""
import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

source = Path(__file__).resolve().parents[1] / "code" / "appel_agent.py"
spec = importlib.util.spec_from_file_location("appel_agent", source)
assert spec is not None and spec.loader is not None
agent = importlib.util.module_from_spec(spec)
spec.loader.exec_module(agent)


class JournalTest(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.journal = Path(dossier.name) / "test.md"
        cible = patch.object(agent, "JOURNAL", self.journal)
        cible.start()
        self.addCleanup(cible.stop)
        simulation = patch.object(agent.subprocess, "run")
        self.lancer = simulation.start()
        self.addCleanup(simulation.stop)

    def appel(self):
        return agent.appeler("neo", "PRIVE_QUESTION", "PRIVE_MOTIF")

    def verifier_trace(self, statut):
        texte = self.journal.read_text(encoding="utf-8")
        self.assertIn(statut, texte)
        self.assertNotIn("PRIVE_", texte)
        self.assertEqual(texte.count("### "), 1)

    def test_succes_sans_contenu(self):
        self.lancer.return_value = subprocess.CompletedProcess(
            [], 0, "PRIVE_REPONSE", "PRIVE_ERREUR")
        self.assertEqual(self.appel()["reponse"], "PRIVE_REPONSE")
        self.verifier_trace("ok")

    def test_executable_absent(self):
        self.lancer.side_effect = FileNotFoundError("PRIVE_CHEMIN")
        with self.assertRaises(FileNotFoundError):
            self.appel()
        self.assertTrue(self.journal.exists())
        self.verifier_trace("indisponible")

    def test_refus_sans_recopier_la_cible(self):
        with self.assertRaises(ValueError):
            agent.appeler("PRIVE_CIBLE", "Q", "R")
        self.lancer.assert_not_called()
        self.assertTrue(self.journal.exists())
        self.verifier_trace("refus")

    def test_erreur_sans_sortie_brute(self):
        self.lancer.return_value = subprocess.CompletedProcess(
            [], 1, "", "PRIVE_ERREUR")
        self.assertEqual(self.appel()["reponse"], "")
        self.verifier_trace("erreur")

    def test_delai_sans_nouvel_envoi(self):
        self.lancer.side_effect = subprocess.TimeoutExpired("PRIVE_CMD", 120)
        self.assertIn("timeout", self.appel()["statut"])
        self.lancer.assert_called_once()
        self.verifier_trace("timeout")

#!/usr/bin/env python3
"""Appel inter-agents : une cible autorisée, sans relais automatique.

Usage : python3 appel_agent.py <profil> <question> <raison>
La raison reste acceptée pour compatibilité, sans être consignée.
Ne pas fournir de données sensibles : les arguments de commande et
la sortie standard peuvent être visibles. L’application appelante doit
contrôler l’identité, les permissions et la validation humaine.
"""
import subprocess
import sys
import json
from datetime import datetime
from pathlib import Path

# À adapter : chemin du journal d'appels sur votre propre installation.
JOURNAL = Path("./journal/appels-inter-agents.md")

# À adapter : profils que l’agent central est autorisé à solliciter.
AUTORISES = {"neo", "morpheus", "specialiste-a", "specialiste-b", "generaliste"}


def appeler(profil, question, raison, timeout=120):
    if profil not in AUTORISES:
        journaliser("hors liste", "refus", 0)
        raise ValueError("Profil non autorisé pour un appel inter-agents")

    debut = datetime.now()
    try:
        proc = subprocess.run(
            ["hermes", "-p", profil, "chat", "-q", question],
            capture_output=True, text=True, timeout=timeout,
        )
        duree = (datetime.now() - debut).total_seconds()
        reponse = proc.stdout.strip() if proc.returncode == 0 else ""
        statut = "ok" if proc.returncode == 0 else f"erreur (code {proc.returncode})"
    except OSError:
        journaliser(profil, "indisponible", (datetime.now() - debut).total_seconds())
        raise
    except subprocess.TimeoutExpired:
        duree = timeout
        reponse = ""
        statut = f"timeout ({timeout}s)"

    journaliser(profil, statut, duree)
    return {"profil": profil, "statut": statut, "reponse": reponse, "duree_s": duree}


def journaliser(profil, statut, duree):
    JOURNAL.parent.mkdir(parents=True, exist_ok=True)
    horodatage = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ligne = (
        f"\n### {horodatage}, cible : {profil}\n"
        f"- **Statut** : {statut} ({duree:.1f}s)\n"
    )
    with open(JOURNAL, "a", encoding="utf-8") as f:
        f.write(ligne)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage : appel_agent.py <profil> <question> <raison>")
        sys.exit(1)
    _, profil, question, raison = sys.argv
    resultat = appeler(profil, question, raison)
    print(json.dumps(resultat, ensure_ascii=False, indent=2))

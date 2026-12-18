[also read in English further below]

# Code réel

Trois exemples à adapter. Les tests du journal utilisent des données
fictives et ne lancent aucun agent.

## `audit_accents.py`

**Pourquoi il existe :** une discipline de qualité appliquée systématiquement
avant toute publication, pas une vérification ponctuelle. Vérifie l'absence
de fautes d'accent dans un texte ou un fichier, en ignorant le code inline,
les chemins et les identifiants techniques pour éviter les faux positifs.

```
python3 audit_accents.py "le cout du modele"
# 2 mot(s) sans accent :
#   « cout » -> « coût »  x1
#   « modele » -> « modèle »  x1
```

## `appel_agent.py`

Depuis la racine du dépôt, avec Python 3.9 ou plus récent :

```sh
python3 -B -m unittest discover -s tests -v
```

[Tests](../tests/test_appel_agent.py) : succès, refus, erreur, délai
et exécutable absent. Le processus externe est simulé. Le journal de
ce script conserve la cible autorisée (ou une mention de refus),
l’heure, le statut et la durée. L’argument de motif reste accepté pour
compatibilité. Les erreurs ne renvoient plus les sorties brutes.
Les anciens journaux ne sont pas nettoyés par cette modification.

Le script contrôle la cible, pas l’identité de l’appelant. Restreignez
l’exécution et l’accès au journal. N’utilisez pas de secrets : les
arguments, l’historique du terminal et la réponse peuvent être visibles.
Ne relancez pas un appel incertain sans vérifier son effet.

## `check_firewall_exception.py`

**L'incident qui l'a produit :** un service web privé, accessible
uniquement par un réseau privé (Tailscale), ne répondait à aucune requête
externe. La connexion TCP s'établissait, confirmée par `nc`, mais aucune
réponse HTTP n'arrivait jamais. Cause réelle, trouvée après plusieurs
fausses pistes (interface réseau, cache applicatif) : le pare-feu macOS
n'avait jamais reçu d'autorisation explicite pour ce binaire précis, et
bloquait en silence, sans aucun message d'erreur ni côté serveur ni côté
client. Ce script vérifie ce point précis avant qu'il ne redevienne un
incident.

---

# Real code

Three examples to adapt. Log tests use synthetic data and no live agent.

## `audit_accents.py`

A quality discipline applied systematically before any publication, not a
one-off check. Checks for missing accents in French text or files, while
ignoring inline code, paths, and technical identifiers to avoid false
positives.

## `appel_agent.py`

From the repository root with Python 3.9 or later:

```sh
python3 -B -m unittest discover -s tests -v
```

[Tests](../tests/test_appel_agent.py) simulate success, denial, errors,
timeout and missing executable. This log keeps the allowed target or a
denial label, timestamp, status and duration. The reason argument stays
for compatibility. Errors no longer return raw process output. Previous
logs are not scrubbed. The script checks the target, not caller identity.
Restrict execution and log access. Never pass secrets: arguments, shell
history and replies may be visible. Check uncertain effects before retrying.

## `check_firewall_exception.py`

**The incident that produced it:** a private web service, reachable only
over a private network (Tailscale), answered no external request at all.
The TCP connection established fine, confirmed with `nc`, but no HTTP
response ever came back. Real cause, found after several false leads
(network interface, application cache): the macOS firewall had never been
given explicit permission for that exact binary, and silently blocked it,
with no error message on either side. This script checks that exact point
before it becomes an incident again.

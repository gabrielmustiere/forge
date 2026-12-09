#!/usr/bin/env python3
"""Vérifie que chaque commande citée dans le plugin est tapable telle quelle.

Les skills d'un plugin ne répondent qu'à leur nom préfixé : `/forge:sync`, pas
`/sync`. Une suite conseillée sans préfixe ne fait rien — ou pire, tombe sur une
commande native de Claude Code (`/help`, `/status`, `/review`) et sort
l'utilisateur du pipeline sans qu'il s'en aperçoive. C'est déjà arrivé.

Deux erreurs détectées :
  1. sous plugins/forge/ : un nom de skill cité en commande sans le préfixe `forge:` ;
  2. partout (plugin, README, site) : un `/forge:<nom>` qui ne correspond à aucun
     skill existant (renommage oublié, faute de frappe).

Le site et le README ne sont pas soumis à la règle 1 : ils citent volontairement
la forme sans préfixe comme contre-exemple (« jamais /feature-pitch »). Dans le
plugin, une ligne qui le fait à dessein porte le marqueur `<!-- contre-exemple -->`
(invisible au rendu) : la règle 1 l'ignore, la règle 2 continue de s'appliquer.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "forge"
SKILLS = sorted(p.name for p in (PLUGIN / "skills").iterdir() if (p / "SKILL.md").is_file())

# Un nom de skill précédé d'un `/` qui n'est pas un segment de chemin
# (`forge/stack.md`, `skills/review/`, `*/estimate.md`, `<code>/help`).
UNPREFIXED = re.compile(
    r"(?<![\w./:~}*>\-])/("
    + "|".join(map(re.escape, sorted(SKILLS, key=len, reverse=True)))
    + r")(?![\w-]|/|\.\w)"
)
COUNTER_EXAMPLE = "<!-- contre-exemple -->"
PREFIXED = re.compile(r"/forge:([a-z0-9-]+)")

# Noms cités à dessein sans être des skills : un skill retiré dont la doc raconte
# le remplacement, un gabarit générique (« /forge:xxx est introuvable »).
NOT_SKILLS_ON_PURPOSE = {"report", "xxx"}

OTHER_SOURCES = [ROOT / "README.md", *sorted((ROOT / "site").rglob("*.html")), ROOT / "site" / "llms.txt"]


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def main() -> int:
    errors = []
    plugin_files = sorted(PLUGIN.rglob("*.md"))

    for path in plugin_files + [p for p in OTHER_SOURCES if p.is_file()]:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        if path in plugin_files:
            for m in UNPREFIXED.finditer(text):
                start = text.rfind("\n", 0, m.start()) + 1
                end = text.find("\n", m.end())
                if COUNTER_EXAMPLE in text[start:end if end != -1 else None]:
                    continue
                errors.append(f"{rel}:{line_of(text, m.start())}: `/{m.group(1)}` sans préfixe → `/forge:{m.group(1)}`")
        for m in PREFIXED.finditer(text):
            if m.group(1) not in SKILLS and m.group(1) not in NOT_SKILLS_ON_PURPOSE:
                errors.append(f"{rel}:{line_of(text, m.start())}: `/forge:{m.group(1)}` ne correspond à aucun skill")

    if errors:
        print("Références de commande invalides :", file=sys.stderr)
        for e in errors:
            print(f"  {e}", file=sys.stderr)
        return 1
    print(f"OK — {len(SKILLS)} skills, toutes les commandes citées sont préfixées et existent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

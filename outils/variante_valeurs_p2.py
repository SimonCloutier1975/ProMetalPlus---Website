"""Variante « proposition 2 » de la section Entreprise : les 3 piliers, puis une bande
« Au quotidien » avec les 4 autres valeurs (Qualité, Savoir, Respect des autres,
Santé et bien-être). La page principale garde la proposition 1 (piliers et valeurs
regroupés) ; cette variante sert uniquement à comparer.

Utilisé par outils/generer-maquette-autonome.py (fonction transformer).
"""
import re

TITRE = {
    "fr": "Au quotidien, nous visons l'excellence par :",
    "en": "Every day, we strive for excellence through:",
}
ARIA = {"fr": "Nos piliers", "en": "Our pillars"}


def _bloc_ul(html, debut):
    """Retourne (début, fin) du <ul> qui commence à `debut`, en tenant compte des <ul> imbriqués."""
    niveau, i = 0, debut
    for m in re.finditer(r"<ul\b|</ul>", html[debut:]):
        niveau += 1 if m.group(0) == "<ul" else -1
        if niveau == 0:
            return debut, debut + m.end()
    raise ValueError("liste non fermée")


def transformer(html, langue):
    m = re.search(r'<ul class="pillars pillars-grouped"[^>]*>', html)
    assert m, "bandeau des piliers introuvable"
    debut, fin = _bloc_ul(html, m.start())
    bloc = html[debut:fin]
    piliers = re.findall(r'<div class="g-head">\s*(<span class="pillar-icon".*?</span>)\s*(<div>.*?</div>)\s*</div>\s*<ul class="g-values">(.*?)</ul>', bloc, re.S)
    assert len(piliers) == 3, len(piliers)
    lis = "".join(f"\n          <li>\n            {ico}\n            {txt}\n          </li>" for ico, txt, _ in piliers)
    valeurs = "".join(re.findall(r"<li>.*?</li>", piliers[0][2] + piliers[1][2], re.S))
    assert valeurs.count("<li>") == 4
    nouveau = f'''<div class="pillars-wrap">
        <ul class="pillars" aria-label="{ARIA[langue]}">{lis}
        </ul>
        <div class="daily">
          <p class="daily-title">{TITRE[langue]}</p>
          <ul>{valeurs}</ul>
        </div>
        </div>'''
    return html[:debut] + nouveau + html[fin:]

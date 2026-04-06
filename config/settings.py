# config/settings.py

TRUSTED_SOURCES = [
    "https://www.marchespublics.gov.ma",
    "https://e-moutadawil.ocp-group.ma",
    "https://achat.oncf.ma",
    "http://www.onep.ma/avis_ao.asp",
    "https://www.adm.co.ma",
    "https://www.bkam.ma"
]

# Configuration des modèles pour optimiser les coûts (Haiku pour le tri, Sonnet pour l'expertise)
MODELS = {
    "fast": "claude-3-haiku-20240307",
    "expert": "claude-3-5-sonnet-20240620"
}
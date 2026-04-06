L’objectif est simple : gagner du temps et prendre de meilleures décisions face aux appels d’offres.

Ce système automatise tout le processus :

 Recherche automatique des appels d’offres sur les principales plateformes marocaines (PMP, OCP, ONCF, etc.)
 Lecture et extraction des documents (en français et en arabe)
  Évaluation intelligente pour savoir si un appel d’offre vaut vraiment le coup

 Résultat : un score clair (sur 100) pour t’aider à décider rapidement.

 Comment ça fonctionne 

Le système fonctionne comme une petite équipe intelligente avec CrewAI :

 Agent Scout (Explorateur)

Il parcourt le web pour trouver les bons appels d’offres
→ utilise Exa.ai pour une recherche intelligente

Agent Harvester (Documentaliste)

Il récupère et nettoie les données des sites (souvent complexes)
→ utilise Apify pour scraper efficacement

 Agent Strategist (Analyste)

Il analyse les appels d’offres comme un expert
→ utilise Claude 3.5 Sonnet pour donner un score et une recommandation

 Stack technique
 Framework : CrewAI
 Modèles IA :
Claude-3-Haiku → rapide et économique (tri & extraction)
Claude 3.5 Sonnet → analyse avancée
 Outils :
Exa Search API
Apify SDK

 Base de données :
PostgreSQL
Déduplication avec hash SHA-256
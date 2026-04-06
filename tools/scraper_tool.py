from apify_client import ApifyClient
from crewai.tools import tool
import os

@tool("extract_tender_content")
def extract_content(url: str):
    """Extrait le contenu textuel complet d'une page d'appel d'offres."""
    client = ApifyClient(os.getenv("APIFY_API_TOKEN"))
    
    # Appel à un acteur de type "Website Content Crawler"
    # Idéal pour transformer du HTML sale en Markdown propre pour le LLM
    run_input = {
        "startUrls": [{"url": url}],
        "maxCrawlPages": 1,
        "crawlerType": "playwright:firefox", # Pour gérer le JS des sites marocains
    }
    
    run = client.actor("apify/website-content-crawler").call(run_input=run_input)
    
    # On récupère le texte simplifié
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        return item.get("markdown", "Contenu non extractible")
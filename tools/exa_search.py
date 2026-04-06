import os
from exa_py import Exa
from crewai.tools import tool
from dotenv import load_dotenv

load_dotenv()

class TenderSearchTool:
    @tool("search_moroccan_tenders")
    def search_tenders(query: str):
        """Recherche des appels d'offres au Maroc via recherche sémantique web."""
        exa = Exa(api_key=os.getenv("EXA_API_KEY"))
        
        # On force la recherche sur le domaine marocain et des mots clés spécifiques
        enhanced_query = f"Appels d'offres publics Maroc {query} deadline 2026"
        
        results = exa.search(
            enhanced_query,
            num_results=10,
            use_autoprompt=True,
            type="neural" # Recherche sémantique, pas juste des mots-clés
        )
        return results
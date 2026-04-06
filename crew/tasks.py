from crewai import Task

class AODetectorTasks:

    def discovery_task(self, agent, company_input):
        return Task(
            description=f"""
                1. Utilise les outils de recherche pour identifier les AO publiés cette semaine au Maroc.
                2. Analyse si l'AO est pertinent pour ce profil : {company_input}.
                3. Identifie au moins 5 opportunités sérieuses.
            """,
            expected_output="Une liste d'objets contenant : titre, lien, maître d'ouvrage et date limite.",
            agent=agent
        )

    def extraction_task(self, agent):
        return Task(
            description="""
                Pour chaque AO identifié, accède à l'URL et extrais le contenu textuel complet.
                Récupère le texte brut sans traduire.
            """,
            expected_output="Le texte brut structuré pour chaque appel d'offres.",
            agent=agent
        )

    def scoring_task(self, agent, company_input):
        return Task(
            description=f"""
                Compare chaque AO avec le profil : {company_input}.
                Donne un score (0-100), une justification et une recommandation.
                RETOURNE LE RÉSULTAT AU FORMAT JSON UNIQUEMENT.
            """,
            expected_output="""
                Un rapport final au format JSON :
                [
                  {{
                    "titre": "...",
                    "score": 85,
                    "justification": "...",
                    "recommandation": "...",
                    "lien": "..."
                  }}
                ]
            """,
            agent=agent
            # On a supprimé output_json=True qui causait l'erreur
        )
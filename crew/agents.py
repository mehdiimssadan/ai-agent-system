import os
from crewai import Agent
from tools.exa_search import TenderSearchTool
from tools.scraper_tool import extract_content
from dotenv import load_dotenv

load_dotenv()

# CrewAI utilisera la clé ANTHROPIC_API_KEY présente dans ton .env automatiquement
llm_model = "anthropic/claude-3-5-sonnet-20240620"

class AODetectorAgents:
    
    def scout_agent(self):
        return Agent(
            role="Scout de Marchés Publics",
            goal="Identifier les nouveaux appels d'offres au Maroc",
            backstory="Expert en navigation sur les portails gouvernementaux.",
            tools=[TenderSearchTool.search_tenders],
            llm=llm_model, 
            verbose=True,
            allow_delegation=False
        )

    def harvester_agent(self):
        return Agent(
            role="Documentaliste IA",
            goal="Extraire le texte brut des URLs d'appels d'offres.",
            backstory="Expert en extraction de données textuelles propres.",
            tools=[extract_content],
            llm=llm_model,
            verbose=True,
            allow_delegation=False
        )

    def strategist_agent(self):
        return Agent(
            role="Analyste Senior",
            goal="Évaluer la pertinence de l'AO et décider si l'entreprise doit candidater.",
            backstory="Expert en stratégie avec 15 ans d'expérience au Maroc.",
            llm=llm_model,
            verbose=True,
            allow_delegation=True
        )
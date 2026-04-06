from crewai import Crew, Process
from crew.agents import AODetectorAgents
from crew.tasks import AODetectorTasks

class AODetectorCrew:
    def __init__(self, company_input):
        """
        Initialise l'équipage avec l'entrée de l'utilisateur.
        company_input peut être une URL de site web ou une description texte.
        """
        self.company_input = company_input
        self.agents_factory = AODetectorAgents()
        self.tasks_factory = AODetectorTasks()

    def setup_crew(self):
        # 1. On instancie nos 3 agents
        scout = self.agents_factory.scout_agent()
        harvester = self.agents_factory.harvester_agent()
        strategist = self.agents_factory.strategist_agent()

        # 2. On instancie nos 3 tâches en leur passant l'input de l'entreprise
        task_1 = self.tasks_factory.discovery_task(scout, self.company_input)
        task_2 = self.tasks_factory.extraction_task(harvester)
        task_3 = self.tasks_factory.scoring_task(strategist, self.company_input)

        # 3. On configure l'équipage (The Crew)
        return Crew(
            agents=[scout, harvester, strategist],
            tasks=[task_1, task_2, task_3],
            process=Process.sequential, # Important: A -> B -> C
            verbose=True,               # Pour voir l'IA "réfléchir" dans le terminal
            memory=True                 # Permet au Strategist de voir les URLs du Scout
        )

    def kickoff(self):
        """Lance l'exécution du pipeline."""
        crew = self.setup_crew()
        return crew.kickoff()
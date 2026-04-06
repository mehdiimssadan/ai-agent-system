from crew.crew import AODetectorCrew
from db.logs import DatabaseManager
import json

def run_ao_intelligence_system():
    print("--- 🚀 DÉMARRAGE DU SYSTÈME AO DETECTOR (MAROC) ---")
    
    # 1. INPUT : Ici, on simule l'entrée utilisateur
    # Tu peux tester avec une URL ou une description textuelle
    company_input = """
    Cabinet de conseil en transformation digitale basé à Casablanca. 
    Expertise : IA, Data Analytics et Développement Cloud. 
    Références : Secteur bancaire et industrie automobile au Maroc.
    """

    # 2. INITIALISATION : On prépare l'équipage
    ao_crew = AODetectorCrew(company_input=company_input)

    # 3. KICKOFF : L'IA commence à travailler (Scouting -> Harvesting -> Scoring)
    print(f"Analyse en cours pour : {company_input[:50]}...")
    result = ao_crew.kickoff()

    # 4. PERSISTENCE : Sauvegarde dans la base de données
    db = DatabaseManager()
    
    try:
        # On tente de parser le résultat JSON du Strategist
        # CrewAI retourne souvent un objet 'CrewOutput', on extrait le 'raw' ou 'json_dict'
        final_reports = result.to_dict() if hasattr(result, 'to_dict') else json.loads(result)
        
        print("\n--- ✅ ANALYSE TERMINÉE : RÉSULTATS ---")
        for ao in final_reports:
            print(f"📌 AO : {ao.get('titre')}")
            print(f"📊 SCORE : {ao.get('score')}/100")
            print(f"💡 REC : {ao.get('recommandation')}")
            print("-" * 30)
            
            # Sauvegarde physique en DB
            db.save_tender({
                'title': ao.get('titre'),
                'source_url': ao.get('lien'),
                'deadline': '2026-05-01' # Exemple, à extraire dynamiquement
            })
            
    except Exception as e:
        print(f"Erreur lors du traitement final : {e}")
        print("Résultat brut de l'IA :", result)
    finally:
        db.close()

if __name__ == "__main__":
    run_ao_intelligence_system()
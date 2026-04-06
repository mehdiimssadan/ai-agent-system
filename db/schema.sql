-- Extension pour la recherche vectorielle (RAG)
CREATE EXTENSION IF NOT EXISTS vector;

-- 1. Table de l'ADN Entreprise (Stockage longue durée)
CREATE TABLE IF NOT EXISTS company_profile (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    website_url TEXT,
    description TEXT,
    skills TEXT[], -- Liste des compétences extraites
    embeddings vector(1536), -- Vecteur OpenAI ou autre
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Table des Appels d'Offres (AO)
CREATE TABLE IF NOT EXISTS tenders (
    id SERIAL PRIMARY KEY,
    hash_id VARCHAR(64) UNIQUE, -- SHA-256(titre + date) pour déduplication
    title TEXT NOT NULL,
    source_url TEXT,
    maitre_ouvrage TEXT,
    deadline DATE,
    content_raw TEXT, -- Contenu brut (Arabe ou Français)
    content_cleaned TEXT,
    published_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. Table de Scoring et Feedback (L'intelligence)
CREATE TABLE IF NOT EXISTS tender_analysis (
    id SERIAL PRIMARY KEY,
    tender_id INTEGER REFERENCES tenders(id),
    score INTEGER CHECK (score >= 0 AND score <= 100),
    justification TEXT,
    recommendation VARCHAR(50), -- Candidater / À étudier / Passer
    ai_model_used VARCHAR(50), 
    user_feedback BOOLEAN DEFAULT NULL, 
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
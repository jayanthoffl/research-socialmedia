-- Enable pgvector for semantic search and embeddings
CREATE EXTENSION IF NOT EXISTS vector;

-- ==========================================
-- ZONE A: Verified Identity & Reputation
-- ==========================================
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    orcid_id VARCHAR(50) UNIQUE NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    affiliation VARCHAR(255),
    career_stage VARCHAR(100),
    trust_score FLOAT DEFAULT 1.0, -- Base score
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE expertise_tags (
    id SERIAL PRIMARY KEY,
    tag_name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE user_expertise (
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    tag_id INT REFERENCES expertise_tags(id) ON DELETE CASCADE,
    endorsements INT DEFAULT 0,
    PRIMARY KEY (user_id, tag_id)
);

-- ==========================================
-- ZONE B: The Living Portfolio (Works & Data)
-- ==========================================
CREATE TABLE works (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    doi VARCHAR(100) UNIQUE,
    title TEXT NOT NULL,
    abstract TEXT,
    -- 384 dimensions matches the all-MiniLM-L6-v2 local model we will use
    abstract_embedding vector(384), 
    work_type VARCHAR(50), -- 'paper', 'dataset', 'preprint'
    published_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE authorships (
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    work_id UUID REFERENCES works(id) ON DELETE CASCADE,
    is_corresponding BOOLEAN DEFAULT FALSE,
    PRIMARY KEY (user_id, work_id)
);

-- ==========================================
-- ZONE D: Collaboration Marketplace
-- ==========================================
CREATE TABLE opportunities (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    author_id UUID REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    opportunity_type VARCHAR(50), -- 'co-author', 'grant', 'mentorship'
    -- Embed the requirement description to match against user portfolios
    requirement_embedding vector(384), 
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
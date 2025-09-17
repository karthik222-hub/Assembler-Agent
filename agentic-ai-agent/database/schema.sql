-- Agent metadata and configurations
CREATE TABLE agents (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    version INTEGER DEFAULT 1,
    prompt TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Idea variations generated for each prompt
CREATE TABLE ideas (
    id SERIAL PRIMARY KEY,
    agent_id INTEGER REFERENCES agents(id),
    variation_number INTEGER NOT NULL,
    content TEXT NOT NULL,
    selected BOOLEAN DEFAULT FALSE
);

-- Integration suggestions
CREATE TABLE integrations (
    id SERIAL PRIMARY KEY,
    agent_id INTEGER REFERENCES agents(id),
    type VARCHAR(100) NOT NULL,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    config JSONB,
    selected BOOLEAN DEFAULT FALSE
);

-- Output options
CREATE TABLE outputs (
    id SERIAL PRIMARY KEY,
    agent_id INTEGER REFERENCES agents(id),
    option_number INTEGER NOT NULL,
    format VARCHAR(100) NOT NULL,
    description TEXT,
    selected BOOLEAN DEFAULT FALSE
);

-- Performance metrics
CREATE TABLE metrics (
    id SERIAL PRIMARY KEY,
    agent_id INTEGER REFERENCES agents(id),
    execution_time_ms INTEGER,
    cost_usd DECIMAL(10,4),
    success_rate DECIMAL(5,2),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Version control and changelog
CREATE TABLE versions (
    id SERIAL PRIMARY KEY,
    agent_id INTEGER REFERENCES agents(id),
    version_number INTEGER NOT NULL,
    changelog TEXT,
    config JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS facts (
  id INTEGER PRIMARY KEY,
  ts TEXT NOT NULL,
  category TEXT NOT NULL,
  content TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_facts_category ON facts(category);
CREATE INDEX IF NOT EXISTS idx_facts_content ON facts(content);

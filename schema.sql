-- ORGANIZATION
CREATE TABLE IF NOT EXISTS organizations (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    domain TEXT,
    created_at TEXT
);

-- TEAMS
CREATE TABLE IF NOT EXISTS teams (
    id TEXT PRIMARY KEY,
    org_id TEXT,
    name TEXT,
    function TEXT,
    FOREIGN KEY (org_id) REFERENCES organizations(id)
);

-- USERS
CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY,
    full_name TEXT,
    email TEXT,
    role TEXT,
    created_at TEXT
);

-- TEAM MEMBERSHIP
CREATE TABLE IF NOT EXISTS team_memberships (
    user_id TEXT,
    team_id TEXT,
    PRIMARY KEY (user_id, team_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (team_id) REFERENCES teams(id)
);

-- PROJECTS
CREATE TABLE IF NOT EXISTS projects (
    id TEXT PRIMARY KEY,
    team_id TEXT,
    name TEXT,
    type TEXT,
    created_at TEXT,
    FOREIGN KEY (team_id) REFERENCES teams(id)
);

-- SECTIONS
CREATE TABLE IF NOT EXISTS sections (
    id TEXT PRIMARY KEY,
    project_id TEXT,
    name TEXT,
    FOREIGN KEY (project_id) REFERENCES projects(id)
);

-- TASKS
CREATE TABLE IF NOT EXISTS tasks (
    id TEXT PRIMARY KEY,
    project_id TEXT,
    section_id TEXT,
    assignee_id TEXT,
    name TEXT,
    due_date TEXT,
    completed INTEGER,
    created_at TEXT,
    completed_at TEXT,
    FOREIGN KEY (project_id) REFERENCES projects(id),
    FOREIGN KEY (section_id) REFERENCES sections(id),
    FOREIGN KEY (assignee_id) REFERENCES users(id)
);

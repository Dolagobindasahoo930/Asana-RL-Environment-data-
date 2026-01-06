import os
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

# Database Configuration
DB_PATH = os.getenv('DB_PATH', 'output/asana_simulation.sqlite')

# Company Configuration
COMPANY_NAME = os.getenv('COMPANY_NAME', 'FutureTech')
COMPANY_DOMAIN = os.getenv('COMPANY_DOMAIN', 'futuretech.com')
COMPANY_TYPE = "B2B SaaS"

# Data Generation Settings
NUM_USERS = int(os.getenv('NUM_USERS', 6500))
NUM_TEAMS = int(os.getenv('NUM_TEAMS', 12))
NUM_PROJECTS = int(os.getenv('NUM_PROJECTS', 75))
TASKS_PER_PROJECT_MIN = 30
TASKS_PER_PROJECT_MAX = 80

# Date Configuration
COMPANY_AGE_MONTHS = 18  # 1.5 years of history
CURRENT_DATE = datetime.now()
START_DATE = CURRENT_DATE - timedelta(days=COMPANY_AGE_MONTHS * 30)

# Role Distribution (percentages that sum to 100)
ROLE_DISTRIBUTION = {
    'Engineer': 45,
    'Product Manager': 8,
    'Designer': 10,
    'Marketer': 20,
    'Sales': 12,
    'Operations': 5
}

# Team Configuration
TEAMS_CONFIG = [
    {'name': 'Platform Engineering', 'type': 'engineering', 'size': 25},
    {'name': 'Mobile Engineering', 'type': 'engineering', 'size': 18},
    {'name': 'Frontend Engineering', 'type': 'engineering', 'size': 20},
    {'name': 'Backend Engineering', 'type': 'engineering', 'size': 22},
    {'name': 'Growth Marketing', 'type': 'marketing', 'size': 15},
    {'name': 'Content Marketing', 'type': 'marketing', 'size': 12},
    {'name': 'Product Management', 'type': 'product', 'size': 10},
    {'name': 'Design', 'type': 'design', 'size': 12},
    {'name': 'Sales', 'type': 'sales', 'size': 25},
    {'name': 'Customer Success', 'type': 'operations', 'size': 15},
    {'name': 'IT Operations', 'type': 'operations', 'size': 8},
    {'name': 'DevOps', 'type': 'engineering', 'size': 10}
]

# Project Type Distribution
PROJECT_TYPES = {
    'sprint': 0.35,         # 35% - Engineering sprints
    'campaign': 0.25,       # 25% - Marketing campaigns
    'initiative': 0.20,     # 20% - Cross-functional initiatives
    'ongoing': 0.15,        # 15% - Ongoing operations
    'bug_tracking': 0.05    # 5% - Bug tracking
}

# Task Configuration (Based on Asana benchmarks)
TASK_UNASSIGNED_RATE = 0.15  # 15% unassigned
TASK_NO_DUE_DATE_RATE = 0.10  # 10% no due date
TASK_OVERDUE_RATE = 0.05      # 5% overdue

# Completion Rates by Project Type (based on Asana "Anatomy of Work" reports)
COMPLETION_RATES = {
    'sprint': 0.78,        # 70-85% range
    'campaign': 0.65,      # 60-70% range
    'initiative': 0.55,    # 50-60% range
    'ongoing': 0.45,       # 40-50% range
    'bug_tracking': 0.70   # 65-75% range
}

# Subtask Configuration
SUBTASK_PROBABILITY = 0.30     # 30% of tasks have subtasks
SUBTASKS_PER_TASK_MIN = 2
SUBTASKS_PER_TASK_MAX = 5

# Comment Configuration
COMMENT_PROBABILITY = 0.40     # 40% of tasks have comments
COMMENTS_PER_TASK_MIN = 1
COMMENTS_PER_TASK_MAX = 8

# Custom Field Configuration
CUSTOM_FIELDS_PER_PROJECT_MIN = 2
CUSTOM_FIELDS_PER_PROJECT_MAX = 5
CUSTOM_FIELD_TYPES = ['text', 'number', 'dropdown', 'date']

# Tag Configuration
NUM_TAGS = 30
TAG_COLORS = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', 
              '#F7DC6F', '#BB8FCE', '#85C1E2', '#F8B739', '#52B788']

# Attachment Configuration
ATTACHMENT_PROBABILITY = 0.25  # 25% of tasks have attachments
ATTACHMENTS_PER_TASK_MIN = 1
ATTACHMENTS_PER_TASK_MAX = 3
ATTACHMENT_TYPES = ['pdf', 'image', 'document', 'spreadsheet', 'presentation']

# Section Names by Project Type
SECTION_TEMPLATES = {
    'sprint': ['Backlog', 'To Do', 'In Progress', 'Code Review', 'Testing', 'Done'],
    'campaign': ['Planning', 'Content Creation', 'Review', 'Scheduled', 'Published'],
    'initiative': ['Proposed', 'Planning', 'In Progress', 'On Hold', 'Completed'],
    'ongoing': ['New', 'In Progress', 'Blocked', 'Done'],
    'bug_tracking': ['New', 'Triaged', 'In Progress', 'Fixed', 'Verified', 'Closed']
}

# Priority Distribution
PRIORITY_DISTRIBUTION = {
    'low': 0.30,
    'medium': 0.45,
    'high': 0.20,
    'urgent': 0.05
}

# Logging Configuration
LOG_LEVEL = 'INFO'
SHOW_PROGRESS_BARS = True



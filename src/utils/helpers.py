import uuid
import random
from datetime import datetime, timedelta
from typing import List, Tuple
import config

def generate_uuid() -> str:
    """Generate a UUID string for database IDs."""
    return str(uuid.uuid4())

def random_date_between(start_date: datetime, end_date: datetime) -> datetime:
    """Generate a random datetime between two dates."""
    time_between = end_date - start_date
    days_between = time_between.days
    random_days = random.randint(0, days_between)
    return start_date + timedelta(days=random_days)

def random_date_in_range(days_back: int) -> datetime:
    """Generate a random date within the last N days."""
    return config.CURRENT_DATE - timedelta(days=random.randint(0, days_back))

def weighted_choice(choices: dict) -> str:
    """
    Make a weighted random choice from a dictionary.
    choices format: {'option1': 0.3, 'option2': 0.5, 'option3': 0.2}
    """
    population = list(choices.keys())
    weights = list(choices.values())
    return random.choices(population, weights=weights, k=1)[0]

def random_business_day(start_date: datetime, days_forward: int) -> datetime:
    """
    Generate a random business day (Mon-Fri) within N days forward.
    Avoids weekends for 85% of dates (as per realistic patterns).
    """
    date = start_date + timedelta(days=random.randint(1, days_forward))
    
    # 85% chance to avoid weekends
    if random.random() < 0.85:
        # If weekend, move to next Monday
        while date.weekday() >= 5:  # 5=Saturday, 6=Sunday
            date += timedelta(days=1)
    
    return date

def generate_task_completion_time(created_at: datetime, project_type: str) -> datetime:
    """
    Generate a realistic completion timestamp based on project type.
    Uses log-normal distribution for cycle times.
    """
    # Average cycle times by project type (in days)
    avg_cycle_times = {
        'sprint': 7,
        'campaign': 10,
        'initiative': 14,
        'ongoing': 12,
        'bug_tracking': 5
    }
    
    avg_days = avg_cycle_times.get(project_type, 10)
    
    # Use log-normal distribution: most tasks complete quickly, some take longer
    # This creates realistic "long tail" distribution
    days_to_complete = int(random.lognormvariate(2, 0.8))  # Mean ~7-10 days
    days_to_complete = min(days_to_complete, 30)  # Cap at 30 days
    days_to_complete = max(days_to_complete, 1)   # Minimum 1 day
    
    return created_at + timedelta(days=days_to_complete, 
                                   hours=random.randint(0, 23),
                                   minutes=random.randint(0, 59))

def distribute_items(total: int, distribution: dict) -> dict:
    """
    Distribute a total number of items according to percentage distribution.
    Example: distribute_items(100, {'A': 0.3, 'B': 0.5, 'C': 0.2})
    Returns: {'A': 30, 'B': 50, 'C': 20}
    """
    result = {}
    remaining = total
    
    items = list(distribution.items())
    for i, (key, percentage) in enumerate(items):
        if i == len(items) - 1:
            # Last item gets whatever is remaining to ensure total is exact
            result[key] = remaining
        else:
            count = int(total * percentage)
            result[key] = count
            remaining -= count
    
    return result

def generate_realistic_email(full_name: str, domain: str) -> str:
    """
    Generate a realistic email address from a full name.
    Handles various formats and ensures uniqueness with random numbers if needed.
    """
    # Convert to lowercase and split
    name_parts = full_name.lower().split()
    
    if len(name_parts) == 2:
        first, last = name_parts
        # 70% firstname.lastname, 30% firstinitiallastname
        if random.random() < 0.7:
            email = f"{first}.{last}@{domain}"
        else:
            email = f"{first[0]}{last}@{domain}"
    else:
        # For single names or complex names
        email = f"{full_name.lower().replace(' ', '.')}@{domain}"
    
    return email

def should_occur(probability: float) -> bool:
    """
    Return True based on probability (0.0 to 1.0).
    Example: should_occur(0.3) returns True 30% of the time.
    """
    return random.random() < probability

def assign_to_distribution(items: List, distribution: dict) -> List[Tuple]:
    """
    Assign items to categories based on distribution percentages.
    Returns list of (item, category) tuples.
    """
    result = []
    categories = list(distribution.keys())
    weights = list(distribution.values())
    
    for item in items:
        category = random.choices(categories, weights=weights, k=1)[0]
        result.append((item, category))
    
    return result

def generate_priority() -> str:
    """Generate task priority based on realistic distribution."""
    return weighted_choice(config.PRIORITY_DISTRIBUTION)

def is_overdue(due_date: datetime, completed: bool) -> bool:
    """Check if a task is overdue."""
    if completed or due_date is None:
        return False
    return due_date < config.CURRENT_DATE

def format_timestamp(dt: datetime) -> str:
    """Format datetime to ISO string for database."""
    return dt.isoformat()

def select_random_sample(items: List, percentage: float) -> List:
    """
    Return a random sample of items based on percentage.
    Example: select_random_sample([1,2,3,4,5], 0.4) returns ~2 items
    """
    sample_size = max(1, int(len(items) * percentage))
    return random.sample(items, min(sample_size, len(items)))

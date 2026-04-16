def generate_patterns(organization_name):
    """Generate common email patterns for an organization"""
    # Common email patterns
    patterns = [
        "{first}.{last}@" + organization_name.lower().replace(" ", "") + ".com",
        "{first}{last}@" + organization_name.lower().replace(" ", "") + ".com",
        "{last}.{first}@" + organization_name.lower().replace(" ", "") + ".com",
        "{f}{last}@" + organization_name.lower().replace(" ", "") + ".com",
        "{first}.{l}@" + organization_name.lower().replace(" ", "") + ".com",
        "{last}{f}@" + organization_name.lower().replace(" ", "") + ".com",
        "{first}@" + organization_name.lower().replace(" ", "") + ".com",
        "{last}@" + organization_name.lower().replace(" ", "") + ".com",
        "{first}_{last}@" + organization_name.lower().replace(" ", "") + ".com",
        "{last}_{first}@" + organization_name.lower().replace(" ", "") + ".com"
    ]
    
    return patterns

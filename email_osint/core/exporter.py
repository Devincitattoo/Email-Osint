import json
import csv
import os
from datetime import datetime

def export_to_json(data, filename):
    """Export scan results to JSON format"""
    # Add export timestamp
    data['export_timestamp'] = datetime.utcnow().isoformat()
    
    # Ensure filename has .json extension
    if not filename.endswith('.json'):
        filename += '.json'
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, default=str)
    
    return filename

def export_to_csv(data, filename):
    """Export scan results to CSV format"""
    # Ensure filename has .csv extension
    if not filename.endswith('.csv'):
        filename += '.csv'
    
    # Flatten the data structure for CSV
    flattened_data = _flatten_data(data)
    
    # Write to CSV
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        if flattened_data:
            writer = csv.DictWriter(f, fieldnames=flattened_data[0].keys())
            writer.writeheader()
            writer.writerows(flattened_data)
    
    return filename

def _flatten_data(data, parent_key='', sep='_'):
    """Flatten nested dictionaries for CSV export"""
    items = []
    
    # Handle the top-level fields
    simple_fields = {}
    complex_fields = {}
    
    for key, value in data.items():
        if isinstance(value, (str, int, float, bool)) or value is None:
            simple_fields[key] = value
        else:
            complex_fields[key] = value
    
    # Add simple fields to items
    items.append(simple_fields)
    
    # Process complex fields
    for key, value in complex_fields.items():
        new_key = f"{parent_key}{sep}{key}" if parent_key else key
        
        if isinstance(value, list):
            # For lists, create separate rows
            for i, item in enumerate(value):
                if isinstance(item, dict):
                    flattened_item = _flatten_dict(item, f"{new_key}{sep}{i}")
                    # Merge with existing simple fields
                    merged = simple_fields.copy()
                    merged.update(flattened_item)
                    items.append(merged)
                else:
                    # For simple list items
                    items.append({**simple_fields, new_key: str(item)})
        elif isinstance(value, dict):
            # For dicts, flatten recursively
            flattened_dict = _flatten_dict(value, new_key)
            # Merge with existing simple fields
            merged = simple_fields.copy()
            merged.update(flattened_dict)
            items.append(merged)
    
    # If we only have simple fields and no complex fields processed
    if len(items) == 1:
        return items
    
    # Remove the first item if we've added more specific rows
    if len(items) > 1:
        items = items[1:]
    
    return items

def _flatten_dict(d, parent_key='', sep='_'):
    """Helper function to flatten a dictionary"""
    items = {}
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.update(_flatten_dict(v, new_key, sep=sep))
        elif isinstance(v, list):
            # Convert list to string representation
            items[new_key] = '; '.join(str(x) for x in v)
        else:
            items[new_key] = v
    return items

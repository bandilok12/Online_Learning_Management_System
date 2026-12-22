class LMS_Error(Exception):
    """Represent an invalid LMS operation"""
    pass

class Storage_Error(Exception):
    """Represent a problem while reading or writing LMS data"""
    pass

def validate_text(value,field):
    """Return non-empty text after removing extra spaces"""
    if not isinstance(value,str) or not value.strip():
        raise ValueError(f'{field} cannot be empty.')
    return value.strip()

def validate_id(value):
    """Normalize and validate an ID containing letters,numbers,- or _"""
    value = validate_text(value,"ID").upper()
    if not all(char.isalnum() or char in "-_" for char in value):
        raise ValueError("ID must contain only letters,numbers,- or _")
    if not any(char.isalnum() for char in value):
        raise ValueError("ID must contain atleast one letter or number")
    return value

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

def validate_marks(value,minimum,maximum,field):
    """Convert a value to whole-number marks and validate its range"""
    if isinstance(value,bool) or not isinstance(value,(int,str)):
        raise LMS_Error(f'{field} must be a whole number')
    try:
        marks = int(value)
    except ValueError:
        raise LMS_Error(f'{field} must be a whole number') from None
    if not minimum <= marks <= maximum:
        raise LMS_Error(f'{field} must be between {minimum} and {maximum}')
    return marks

def get_record(records,record_id,record_type):
    """Find a record by ID or raise a readable exception"""
    record_id = validate_id(record_id)
    if record_id not in records:
        raise LMS_Error(f"{record_type} {record_id} not found")
    return records[record_id]

def check_duplicate(records,record_id,record_type):
    """Prevent the same ID from being added to a dictionary twice"""
    if record_id in records:
        raise LMS_Error(f"{record_type} {record_id} already exists")

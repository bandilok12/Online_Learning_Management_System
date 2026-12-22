from validation import validate_id,validate_text

class User:
    """Represent shared user details and behavior"""

    num_users = 0 

    def __init__(self,user_id,name):
        """Initialize common user details."""
        self.user_id = validate_id(user_id)
        self.name = validate_text(name,"Name")
        User.num_users += 1

    @classmethod
    def get_num_users(cls):
        """Return the number of User objects created in this process"""
        return User.num_users

    @staticmethod
    def get_user_type():
        """Return the common user type"""
        return "User"
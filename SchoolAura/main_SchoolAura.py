class SchoolERP:
    def __init__(self):
        self.credentials = {
            'teacher': {'user_id': 'teacher1', 'password': 'teach123'},
            'student': {'user_id': 'student1', 'password': 'stud123'},
            'admin': {'user_id': 'admin1', 'password': 'admin123'}
        }

    def authenticate(self, role, user_id, password):
        user = self.credentials.get(role)
        if user and user['user_id'] == user_id and user['password'] == password:
            return True
        return False
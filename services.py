from datetime import datetime

class UserService:
    VALID_GROUPS = {"user", "premium", "admin"}

    def __init__(self, repository):
        self.repository = repository

    def _calculate_age(self, birth_year):
        return datetime.now().year - birth_year

    def _to_output_model(self, user):
        if not user: return None
        out = user.copy()
        out['age'] = self._calculate_age(out.pop('birthYear'))
        return out

    def validate_user_data(self, data, partial=False):
        required = ["firstName", "lastName", "birthYear", "group"]
        if not partial:
            if not all(k in data for k in required):
                return False
        
        if "group" in data and data["group"] not in self.VALID_GROUPS:
            return False
        if "birthYear" in data and not isinstance(data["birthYear"], int):
            return False
        return True

    def list_users(self):
        return [self._to_output_model(u) for u in self.repository.get_all()]

    def get_user(self, user_id):
        return self._to_output_model(self.repository.get_by_id(user_id))

    def create_user(self, data):
        return self._to_output_model(self.repository.save(data))

    def update_user(self, user_id, data):
        updated = self.repository.update(user_id, data)
        return self._to_output_model(updated)

    def delete_user(self, user_id):
        return self.repository.delete(user_id) is not None
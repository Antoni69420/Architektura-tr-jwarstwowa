class UserRepository:
    def __init__(self):
        self._users = {}
        self._current_id = 1

    def get_all(self):
        return list(self._users.values())

    def get_by_id(self, user_id):
        return self._users.get(user_id)

    def save(self, user_data):
        user_id = self._current_id
        user_data['id'] = user_id
        self._users[user_id] = user_data
        self._current_id += 1
        return user_data

    def update(self, user_id, update_data):
        if user_id in self._users:
            self._users[user_id].update(update_data)
            return self._users[user_id]
        return None

    def delete(self, user_id):
        return self._users.pop(user_id, None)
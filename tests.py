import unittest
from app import app

class UserApiTests(unittest.TestCase):
    def setUp(self):
        self.ctx = app.app_context()
        self.ctx.push()
        self.client = app.test_client()

    def test_create_and_get_user(self):
        payload = {
            "firstName": "Jan",
            "lastName": "Kowalski",
            "birthYear": 1990,
            "group": "premium"
        }
        # POST
        res = self.client.post('/users', json=payload)
        self.assertEqual(res.status_code, 201)
        user_id = res.get_json()['id']

        # GET
        res = self.client.get(f'/users/{user_id}')
        data = res.get_json()
        self.assertEqual(data['firstName'], "Jan")
        self.assertIn('age', data)

    def test_invalid_group(self):
        payload = {"firstName": "A", "lastName": "B", "birthYear": 2000, "group": "hacker"}
        res = self.client.post('/users', json=payload)
        self.assertEqual(res.status_code, 400)

if __name__ == '__main__':
    unittest.main()
import os
import unittest
from app import app
from database import init_db
from seed import seed_db

class VideoDBTestCase(unittest.TestCase):

    def setUp(self):
        self.db_filename = 'test_videos.db'
        app.config['TESTING'] = True
        app.config['DATABASE'] = self.db_filename
        self.client = app.test_client()

        # Initialize a clean database for every test
        init_db(self.db_filename)
        seed_db(self.db_filename)

    def tearDown(self):
        os.remove(self.db_filename)

    def test_index(self):
        """Test the index page loads and shows videos."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Big Buck Bunny', response.data)
        self.assertIn(b'Elephants Dream', response.data)
        self.assertIn(b'Sintel', response.data)

if __name__ == '__main__':
    unittest.main()

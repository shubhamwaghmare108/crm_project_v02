import os
import unittest

from config import DB_CONFIG, SECRET_KEY


class ConfigTestCase(unittest.TestCase):
    def test_config_defaults(self):
        self.assertIn('host', DB_CONFIG)
        self.assertIn('user', DB_CONFIG)
        self.assertIn('password', DB_CONFIG)
        self.assertIn('database', DB_CONFIG)
        self.assertTrue(isinstance(SECRET_KEY, str))

    def test_env_override(self):
        os.environ['DB_HOST'] = '127.0.0.1'
        os.environ['SECRET_KEY'] = 'env_secret'

        # reload config module to pick up env changes
        import importlib
        import config as cfg
        importlib.reload(cfg)

        self.assertEqual(cfg.DB_CONFIG['host'], '127.0.0.1')
        self.assertEqual(cfg.SECRET_KEY, 'env_secret')


if __name__ == '__main__':
    unittest.main()

import os
from unittest import TestCase

import django
from django.test import Client


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "erp.settings")
django.setup()


class HealthTests(TestCase):
    def test_postgresql_readiness(self):
        response = Client().get("/api/v1/health/ready")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ready"})

    def test_database_failure_does_not_stop_liveness(self):
        from django.db import connections

        client = Client()
        for alias in ("default", "control"):
            with self.subTest(database=alias):
                database = connections[alias]
                original_port = database.settings_dict["PORT"]
                database.close()
                try:
                    database.settings_dict["PORT"] = "1"
                    self.assertEqual(client.get("/api/v1/health/live").status_code, 200)
                    response = client.get("/api/v1/health/ready")
                    self.assertEqual(response.status_code, 503)
                    self.assertEqual(response.json(), {"status": "unavailable"})
                finally:
                    database.close()
                    database.settings_dict["PORT"] = original_port

                self.assertEqual(client.get("/api/v1/health/ready").status_code, 200)

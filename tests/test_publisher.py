import unittest
from datetime import datetime, timezone
from publisher import due_posts

class ScheduleTests(unittest.TestCase):
    def test_due(self):
        now = datetime(2026, 12, 26, 6, tzinfo=timezone.utc)
        posts = [{'id': 'a', 'scheduled_at': '2026-12-26T08:00:00+02:00'}, {'id': 'b', 'scheduled_at': '2026-12-27T08:00:00+02:00'}]
        self.assertEqual([p['id'] for p in due_posts(posts, now)], ['a'])
    def test_duplicate(self):
        p = {'id': 'a', 'scheduled_at': '2026-12-26T08:00:00+02:00'}
        with self.assertRaises(ValueError):
            due_posts([p, p], datetime.now(timezone.utc))
    def test_timezone_required(self):
        with self.assertRaises(ValueError):
            due_posts([{'id': 'a', 'scheduled_at': '2026-12-26T08:00:00'}], datetime.now(timezone.utc))

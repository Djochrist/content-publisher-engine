"""Local editorial scheduling demo: no external network or account access."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def due_posts(posts, now):
    seen = set()
    due = []
    for post in posts:
        key = post['id']
        if key in seen:
            raise ValueError(f'Duplicate ID: {key}')
        seen.add(key)
        date = datetime.fromisoformat(post['scheduled_at'])
        if date.tzinfo is None:
            raise ValueError('A timezone is required')
        if date <= now:
            due.append(post)
    return sorted(due, key=lambda p: datetime.fromisoformat(p['scheduled_at']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--queue', type=Path, default=Path('posts.json'))
    parser.add_argument('--output', type=Path, default=Path('preview.json'))
    args = parser.parse_args()
    posts = json.loads(args.queue.read_text(encoding='utf-8'))
    due = due_posts(posts, datetime.now(timezone.utc))
    args.output.write_text(json.dumps({'mode': 'simulation', 'due': due}, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'{len(due)} publication(s) à prévisualiser. Aucun envoi externe.')


if __name__ == '__main__':
    main()


import sqlite3
import hashlib

from contextlib import contextmanager
from pathlib import Path

from config.settings import SQLITE_DB_PATH


CREATE_ARTICLES_TABLE = """
CREATE TABLE IF NOT EXISTS articles (
    article_id INTEGER PRIMARY KEY AUTOINCREMENT,

    title TEXT NOT NULL,
    url TEXT NOT NULL UNIQUE,
    publisher TEXT NOT NULL,

    published_at TEXT NOT NULL,
    published_date TEXT NOT NULL,

    summary TEXT,
    content TEXT,

    collected_at TEXT NOT NULL,
    content_hash TEXT
);
"""


@contextmanager
def get_connection(db_path=None):
    """
    Create and manage a SQLite database connection.
    """

    database_path = Path(db_path or SQLITE_DB_PATH)

    database_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(
        str(database_path),
        timeout=30
    )

    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def generate_content_hash(content):
    """
    Generate SHA-256 hash for article content.
    """

    if not content:
        return None

    return hashlib.sha256(
        content.encode("utf-8")
    ).hexdigest()


def init_db(db_path=None):
    """
    Initialize database and create articles table.
    """

    with get_connection(db_path) as connection:

        connection.execute(
            CREATE_ARTICLES_TABLE
        )

    print("SQLite database initialized successfully.")


def save_article(article, db_path=None):
    """
    Insert or update one article.

    URL is unique, so repeated collection will not
    create duplicate article records.

    Existing content is preserved when an incoming
    record has no content.
    """

    content = article.get("content")

    content_hash = generate_content_hash(content)

    query = """
    INSERT INTO articles (
        title,
        url,
        publisher,
        published_at,
        published_date,
        summary,
        content,
        collected_at,
        content_hash
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

    ON CONFLICT(url) DO UPDATE SET

        title = excluded.title,
        publisher = excluded.publisher,
        published_at = excluded.published_at,
        published_date = excluded.published_date,

        summary = CASE
            WHEN excluded.summary IS NOT NULL
                 AND excluded.summary != ''
            THEN excluded.summary
            ELSE articles.summary
        END,

        content = COALESCE(
            excluded.content,
            articles.content
        ),

        collected_at = excluded.collected_at,

        content_hash = COALESCE(
            excluded.content_hash,
            articles.content_hash
        );
    """

    values = (
        article["title"],
        article["url"],
        article["publisher"],
        article["published_at"],
        article["published_date"],
        article.get("summary"),
        content,
        article["collected_at"],
        content_hash
    )

    with get_connection(db_path) as connection:

        connection.execute(query, values)

        result = connection.execute(
            """
            SELECT article_id
            FROM articles
            WHERE url = ?
            """,
            (article["url"],)
        ).fetchone()

        return result["article_id"]


def save_articles(articles, db_path=None):
    """
    Save multiple articles.
    """

    article_ids = []

    for article in articles:

        article_id = save_article(
            article,
            db_path
        )

        article_ids.append(article_id)

    return article_ids


def get_article_by_url(url, db_path=None):
    """
    Retrieve one article using its URL.
    """

    with get_connection(db_path) as connection:

        result = connection.execute(
            """
            SELECT *
            FROM articles
            WHERE url = ?
            """,
            (url,)
        ).fetchone()

        return dict(result) if result else None


def get_all_articles(db_path=None):
    """
    Retrieve all stored articles.
    """

    with get_connection(db_path) as connection:

        results = connection.execute(
            """
            SELECT *
            FROM articles
            ORDER BY published_at DESC
            """
        ).fetchall()

        return [dict(row) for row in results]


def get_article_stats(db_path=None):
    """
    Return basic database statistics.
    """

    query = """
    SELECT
        COUNT(*) AS total_articles,

        SUM(
            CASE
                WHEN content IS NOT NULL
                     AND content != ''
                THEN 1 ELSE 0
            END
        ) AS articles_with_content,

        SUM(
            CASE
                WHEN content IS NULL
                     OR content = ''
                THEN 1 ELSE 0
            END
        ) AS metadata_only_articles

    FROM articles;
    """

    with get_connection(db_path) as connection:

        result = connection.execute(query).fetchone()

        return dict(result)

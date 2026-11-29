import asyncio
from contextlib import asynccontextmanager
from unittest.mock import Mock

import pytest

pytest.importorskip("sqlalchemy")
pytest.importorskip("aiomysql")

from sqlalchemy.engine import make_url  # noqa: E402

from py_tools.connections.db.mysql import DBManager, SQLAlchemyManager  # noqa: E402
from py_tools.connections.db.mysql.client import with_session  # noqa: E402


@pytest.mark.parametrize("user,password", [("user name", "p ass+word@"), ("u/@:+%", "p/@:+%")])
def test_database_url_preserves_credentials(user, password):
    client = SQLAlchemyManager(user=user, password=password, db_name="test")
    parsed = make_url(client.get_db_url())

    assert parsed.username == user
    assert parsed.password == password
    assert password not in client.get_safe_db_url()


def test_engine_initialization_masks_password():
    log = Mock()
    client = SQLAlchemyManager(user="user", password="secret @+", db_name="test", log=log)
    engine = client.init_mysql_engine()
    try:
        assert engine.url.password == "secret @+"
        assert "secret" not in log.debug.call_args.args[0]
        assert "***" in log.debug.call_args.args[0]
    finally:
        asyncio.run(engine.dispose())


def test_managers_keep_instances_and_sessions_separate():
    first_client = SQLAlchemyManager(host="first")
    second_client = SQLAlchemyManager(host="second")
    assert first_client is not second_client
    assert first_client.host == "first"

    class TestManager(DBManager):
        @asynccontextmanager
        async def transaction(self):
            yield "transaction"

        @with_session
        async def selected_session(self, session=None):
            return session

    async def run():
        first = TestManager(session="first session")
        second = TestManager(session="second session")
        assert first is not second
        assert await first.selected_session() == "first session"
        assert await second.selected_session() == "second session"
        assert await first.selected_session(session="explicit session") == "explicit session"
        assert await TestManager().selected_session() == "transaction"

    asyncio.run(run())

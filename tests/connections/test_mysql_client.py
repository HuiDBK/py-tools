import asyncio
from contextlib import asynccontextmanager
from unittest.mock import Mock

import pytest

pytest.importorskip("sqlalchemy")
pytest.importorskip("aiomysql")

from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.engine import make_url  # noqa: E402
from sqlalchemy.ext.asyncio import AsyncSession  # noqa: E402
from sqlalchemy.orm import Mapped, Session, mapped_column  # noqa: E402

from py_tools.connections.db.mysql import BaseOrmTable, DBManager, SQLAlchemyManager  # noqa: E402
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


def test_add_returns_mapped_primary_key_after_flush():
    class DefaultKey(BaseOrmTable):
        __tablename__ = "default_key"

    class CustomKey(BaseOrmTable):
        __tablename__ = "custom_key"

        id: Mapped[int] = mapped_column(default=99)
        record_id: Mapped[int] = mapped_column("record_pk", primary_key=True)

    class CompositeKey(BaseOrmTable):
        __tablename__ = "composite_key"

        id = None
        region: Mapped[str] = mapped_column(primary_key=True)
        sequence: Mapped[int] = mapped_column(primary_key=True)

    engine = create_engine("sqlite://")
    try:
        BaseOrmTable.metadata.create_all(engine, tables=[DefaultKey.__table__, CustomKey.__table__, CompositeKey.__table__])
        with Session(engine) as sqlite_session:
            # 使用 SQLite 的真实 flush，避免测试依赖 MySQL 服务或异步 SQLite 驱动。
            session = Mock(spec=AsyncSession)
            session.add.side_effect = sqlite_session.add
            session.flush.side_effect = sqlite_session.flush
            manager = DBManager(session=session)

            async def run():
                assert await manager.add(DefaultKey()) == 1
                assert await manager.add({}, orm_table=CustomKey) == 1
                assert await manager.add(CompositeKey(region="east", sequence=7)) == ("east", 7)

            asyncio.run(run())
    finally:
        engine.dispose()

# MySQL ORM

以下示例展示 `SQLAlchemyManager` 和 `DBManager` 的基础初始化方式。

```python
import asyncio

from py_tools.connections.db.mysql import BaseOrmTable, DBManager, SQLAlchemyManager


db_client = SQLAlchemyManager(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="123456",
    db_name="hui-demo",
)


async def create_tables():
    async with DBManager.connection() as conn:
        await conn.run_sync(BaseOrmTable.metadata.create_all)


async def main():
    db_client.init_mysql_engine()
    DBManager.init_db_client(db_client)
    await create_tables()


if __name__ == "__main__":
    asyncio.run(main())
```

更完整的调用方式可查看仓库中的 `demo/connections/sqlalchemy_demo/`。

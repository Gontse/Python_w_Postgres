import asyncio
import uuid

from pydantic import ValidationError

from app.database import get_session, init_db, kill_engine
from app.schemas import TaskCreate, UpdateTask
from app import crud


async def main() -> None:
    print("Initialising database...")
    await init_db()

    async with get_session() as session:
        # Create
        try:
            new_task = await crud.create_task(
                session,
                TaskCreate(title="Buy groceries", description="Milk, eggs, bread"),
            )
            print(f"Created: {new_task}")
        except ValidationError as exc:
            print(f"Validation error: {exc}")
            return

        # List all
        tasks = await crud.list_tasks(session)
        print(f"All tasks ({len(tasks)}):")
        for t in tasks:
            print(f"  {t}")

        # Get by id
        fetched = await crud.get_task(session, new_task.id)
        print(f"Fetched by id: {fetched}")

        # Update
        updated = await crud.update_task(
            session,
            new_task.id,
            UpdateTask(completed=True),
        )
        print(f"Updated (completed={updated.completed}): {updated}")

        # List only pending
        pending = await crud.list_tasks(session, only_pending=True)
        print(f"Pending tasks: {len(pending)}")

        # Delete
        deleted = await crud.delete_task(session, new_task.id)
        print(f"Deleted: {deleted}")

        # Confirm gone
        gone = await crud.get_task(session, new_task.id)
        print(f"After delete, get returns: {gone}")

    await kill_engine()


if __name__ == "__main__":
    asyncio.run(main())

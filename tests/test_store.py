import pytest
from app.store import TaskStatus, TaskStore


def test_create_and_list_tasks():
    store = TaskStore()
    t1 = store.create("Build API", priority=1)
    t2 = store.create("Write docs", priority=3)
    tasks = store.list_all()
    assert [t.id for t in tasks] == [t1.id, t2.id]


def test_update_and_filter_status():
    store = TaskStore()
    t = store.create("Deploy service")
    store.update_status(t.id, TaskStatus.DONE)
    assert len(store.list_all(status=TaskStatus.DONE)) == 1
    assert len(store.list_all(status=TaskStatus.TODO)) == 0


def test_invalid_priority():
    store = TaskStore()
    with pytest.raises(ValueError):
        store.create("Bad task", priority=9)

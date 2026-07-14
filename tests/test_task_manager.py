import pytest
from src.task_manager import TaskManager

def test_create_task_success():
    manager = TaskManager()
    task = manager.create_task("Entrega Urgente", "Despachar lote para a zona sul", "Alta")
    assert task["id"] == 1
    assert task["title"] == "Entrega Urgente"
    assert task["status"] == "To Do"
    assert task["priority"] == "Alta"

def test_create_task_empty_title():
    manager = TaskManager()
    with pytest.raises(ValueError, match="O título da tarefa não pode estar vazio."):
        manager.create_task("", "Descrição qualquer")

def test_update_status_success():
    manager = TaskManager()
    task = manager.create_task("Verificar Estoque", "Contagem de paletes")
    updated_task = manager.update_task_status(task["id"], "In Progress")
    assert updated_task["status"] == "In Progress"

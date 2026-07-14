class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.counter = 1

    def create_task(self, title, description, priority="Média"):
        if not title.strip():
            raise ValueError("O título da tarefa não pode estar vazio.")
        task = {
            "id": self.counter,
            "title": title,
            "description": description,
            "status": "To Do",
            "priority": priority
        }
        self.tasks[self.counter] = task
        self.counter += 1
        return task

    def read_tasks(self):
        return list(self.tasks.values())

    def update_task_status(self, task_id, new_status):
        valid_statuses = ["To Do", "In Progress", "Done"]
        if new_status not in valid_statuses:
            raise ValueError("Status inválido.")
        if task_id in self.tasks:
            self.tasks[task_id]["status"] = new_status
            return self.tasks[task_id]
        return None

    def delete_task(self, task_id):
        if task_id in self.tasks:
            return self.tasks.pop(task_id)
        return None

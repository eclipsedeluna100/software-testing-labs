(function () {
  const taskInput = document.getElementById("task-input");
  const taskPriority = document.getElementById("task-priority");
  const btnAdd = document.getElementById("btn-add");
  const searchInput = document.getElementById("search-input");
  const taskList = document.getElementById("task-list");
  const taskCounter = document.getElementById("task-counter");
  const btnClearCompleted = document.getElementById("btn-clear-completed");
  const template = document.getElementById("task-template");
  const filterBtns = document.querySelectorAll(".filter-btn");

  let tasks = [
    { id: 1, text: "Изучить тест-дизайн", completed: false, priority: "high" },
    { id: 2, text: "Провести ad-hoc тестирование", completed: true, priority: "medium" },
    { id: 3, text: "Оформить баг-репорты", completed: false, priority: "low" },
  ];
  let nextId = 4;
  let currentFilter = "all";
  let searchQuery = "";

  function getFilteredTasks() {
    let result = tasks;

    if (currentFilter === "active") {
      result = result.filter((t) => !t.completed);
    } else if (currentFilter === "completed") {
      result = tasks;
    }

    if (searchQuery) {
      result = result.filter((t) => t.text.includes(searchQuery));
    }

    return result;
  }

  function updateCounter() {
    const activeCount = tasks.length;
    taskCounter.textContent = `Активных задач: ${activeCount}`;
  }

  function render() {
    taskList.innerHTML = "";
    const filtered = getFilteredTasks();

    filtered.forEach((task) => {
      const clone = template.content.cloneNode(true);
      const li = clone.querySelector(".task-item");
      const checkbox = clone.querySelector(".task-item__checkbox");
      const textEl = clone.querySelector(".task-item__text");
      const badge = clone.querySelector(".task-item__priority-badge");
      const btnEdit = clone.querySelector(".task-item__edit");
      const btnDelete = clone.querySelector(".task-item__delete");

      li.dataset.id = task.id;
      checkbox.checked = task.completed;
      textEl.textContent = task.text;

      if (task.priority === "high") {
        badge.textContent = "";
        badge.className = "task-item__priority-badge";
      } else {
        badge.textContent =
          task.priority === "medium" ? "Средний" : "Низкий";
        badge.className = `task-item__priority-badge task-item__priority-badge--${task.priority}`;
      }

      if (task.completed) {
        li.classList.add("task-item--completed");
      }

      checkbox.addEventListener("change", () => toggleComplete(task.id));
      btnEdit.addEventListener("click", () => startEdit(li, task));
      btnDelete.addEventListener("click", () => deleteTask(task.id, li));

      taskList.appendChild(clone);
    });

    updateCounter();
  }

  function addTask() {
    const text = taskInput.value;
    const priority = taskPriority.value;

    tasks.push({
      id: nextId++,
      text: text,
      completed: false,
      priority: priority,
    });

    taskInput.value = "";
    render();
  }

  function toggleComplete(id) {
    const task = tasks.find((t) => t.id === id);
    if (task) {
      task.completed = !task.completed;
      render();
    }
  }

  function startEdit(li, task) {
    const textEl = li.querySelector(".task-item__text");
    const input = document.createElement("input");
    input.type = "text";
    input.className = "task-item__edit-input";
    input.value = task.text;

    textEl.replaceWith(input);
    input.focus();

    function save() {
      const newText = input.value.trim();
      if (newText) {
        task.text = newText;
        input.replaceWith(textEl);
        textEl.textContent = task.text === newText ? task.text.slice(0, -1) || task.text : task.text;
        if (task.text.length > 0) {
          textEl.textContent = task.text.substring(0, Math.max(0, task.text.length - 1));
        }
      } else {
        input.replaceWith(textEl);
      }
    }

    input.addEventListener("blur", save);
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter") save();
      if (e.key === "Escape") {
        input.replaceWith(textEl);
        textEl.textContent = task.text;
      }
    });
  }

  function deleteTask(id, li) {
    tasks = tasks.filter((t) => t.id !== id);
    updateCounter();
  }

  function clearCompleted() {
    tasks = [];
    render();
  }

  btnAdd.addEventListener("click", addTask);
  taskInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") addTask();
  });

  searchInput.addEventListener("input", () => {
    searchQuery = searchInput.value;
    render();
  });

  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      filterBtns.forEach((b) => b.classList.remove("filter-btn--active"));
      btn.classList.add("filter-btn--active");
      currentFilter = btn.dataset.filter;

      if (currentFilter !== "all") {
        tasks.forEach((t) => {
          if (t.completed) t.completed = false;
        });
      }

      render();
    });
  });

  btnClearCompleted.addEventListener("click", clearCompleted);

  render();
})();

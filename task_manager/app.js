const STORAGE_KEY = 'focus-task-manager.tasks.v1';

const form = document.querySelector('#task-form');
const input = document.querySelector('#task-input');
const taskList = document.querySelector('#task-list');
const emptyState = document.querySelector('#empty-state');
const taskCount = document.querySelector('#task-count');
const clearCompletedButton = document.querySelector('#clear-completed');
const storageWarning = document.querySelector('#storage-warning');
const filterButtons = [...document.querySelectorAll('[data-filter]')];

let activeFilter = 'all';
let storageAvailable = true;
let tasks = loadTasks();

function loadTasks() {
  try {
    const savedTasks = JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]');
    if (!Array.isArray(savedTasks)) return [];

    return savedTasks.filter((task) => (
      task
      && typeof task.id === 'string'
      && typeof task.title === 'string'
      && typeof task.completed === 'boolean'
    ));
  } catch {
    storageAvailable = false;
    return [];
  }
}

function saveTasks() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks));
    storageAvailable = true;
  } catch {
    storageAvailable = false;
  }
  storageWarning.hidden = storageAvailable;
}

function createTaskId() {
  if (typeof crypto !== 'undefined' && typeof crypto.randomUUID === 'function') {
    return crypto.randomUUID();
  }
  return `${Date.now()}-${Math.random().toString(16).slice(2)}`;
}

function getVisibleTasks() {
  if (activeFilter === 'active') return tasks.filter((task) => !task.completed);
  if (activeFilter === 'completed') return tasks.filter((task) => task.completed);
  return tasks;
}

function renderTasks() {
  const visibleTasks = getVisibleTasks();
  taskList.replaceChildren();

  for (const task of visibleTasks) {
    const item = document.createElement('li');
    item.className = `task-item${task.completed ? ' is-completed' : ''}`;

    const checkbox = document.createElement('input');
    checkbox.className = 'task-checkbox';
    checkbox.type = 'checkbox';
    checkbox.checked = task.completed;
    checkbox.id = `task-${task.id}`;
    checkbox.setAttribute('aria-label', `Mark ${task.title} as ${task.completed ? 'active' : 'completed'}`);
    checkbox.addEventListener('change', () => {
      task.completed = checkbox.checked;
      saveTasks();
      renderTasks();
    });

    const label = document.createElement('label');
    label.className = 'task-label';
    label.htmlFor = checkbox.id;
    label.textContent = task.title;

    const deleteButton = document.createElement('button');
    deleteButton.className = 'delete-button';
    deleteButton.type = 'button';
    deleteButton.textContent = '×';
    deleteButton.setAttribute('aria-label', `Delete ${task.title}`);
    deleteButton.addEventListener('click', () => {
      tasks = tasks.filter((entry) => entry.id !== task.id);
      saveTasks();
      renderTasks();
    });

    item.append(checkbox, label, deleteButton);
    taskList.append(item);
  }

  const remaining = tasks.filter((task) => !task.completed).length;
  taskCount.textContent = `${remaining} ${remaining === 1 ? 'task' : 'tasks'} left`;
  clearCompletedButton.disabled = !tasks.some((task) => task.completed);
  emptyState.hidden = visibleTasks.length > 0;

  if (tasks.length === 0) {
    emptyState.textContent = 'Your list is clear. Add a task to get started.';
  } else if (activeFilter === 'active' && visibleTasks.length === 0) {
    emptyState.textContent = 'All caught up — there are no active tasks.';
  } else if (activeFilter === 'completed' && visibleTasks.length === 0) {
    emptyState.textContent = 'No completed tasks yet.';
  }

  storageWarning.hidden = storageAvailable;
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  const title = input.value.trim();
  if (!title) return;

  tasks.push({ id: createTaskId(), title, completed: false });
  input.value = '';
  activeFilter = 'all';
  updateFilterButtons();
  saveTasks();
  renderTasks();
  input.focus();
});

function updateFilterButtons() {
  for (const button of filterButtons) {
    const selected = button.dataset.filter === activeFilter;
    button.classList.toggle('is-selected', selected);
    button.setAttribute('aria-pressed', String(selected));
  }
}

for (const button of filterButtons) {
  button.addEventListener('click', () => {
    activeFilter = button.dataset.filter;
    updateFilterButtons();
    renderTasks();
  });
}

clearCompletedButton.addEventListener('click', () => {
  tasks = tasks.filter((task) => !task.completed);
  saveTasks();
  renderTasks();
});

renderTasks();
const form = document.getElementById('task-form');
const input = document.getElementById('task-input');
const tasks = document.getElementById('tasks');

function loadTasks() {
  fetch('/api/tasks')
    .then(res => res.json())
    .then(data => {
      tasks.innerHTML = '';
      data.forEach(t => {
        const li = document.createElement('li');
        li.textContent = t.title;
        if (t.done) li.classList.add('done');
        li.onclick = () => toggleTask(t.id);
        tasks.appendChild(li);
      });
    });
}

form.onsubmit = e => {
  e.preventDefault();
  fetch('/api/tasks', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({title: input.value})
  }).then(() => {
    input.value = '';
    loadTasks();
  });
};

function toggleTask(id) {
  fetch('/api/tasks/' + id, { method: 'PUT' }).then(loadTasks);
}

loadTasks();

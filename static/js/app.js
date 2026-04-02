const API_URL = 'http://localhost:5000/api';
let authToken = localStorage.getItem('token');
let currentFilter = 'all';

const authSection = document.getElementById('auth-section');
const appSection = document.getElementById('app-section');
const loginForm = document.getElementById('loginForm');
const registerForm = document.getElementById('registerForm');
const taskForm = document.getElementById('taskForm');
const tasksContainer = document.getElementById('tasks-container');
const messageDiv = document.getElementById('message');

document.getElementById('show-register').addEventListener('click', (e) => {
    e.preventDefault();
    document.getElementById('login-form').classList.add('hidden');
    document.getElementById('register-form').classList.remove('hidden');
});

document.getElementById('show-login').addEventListener('click', (e) => {
    e.preventDefault();
    document.getElementById('register-form').classList.add('hidden');
    document.getElementById('login-form').classList.remove('hidden');
});

loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const email = document.getElementById('login-email').value;
    const password = document.getElementById('login-password').value;
    
    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            authToken = data.access_token;
            localStorage.setItem('token', authToken);
            showMessage('Login successful!', 'success');
            showApp();
            loadTasks();
        } else {
            showMessage(data.error || 'Login failed', 'error');
        }
    } catch (error) {
        showMessage('Network error', 'error');
    }
});

registerForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const email = document.getElementById('register-email').value;
    const password = document.getElementById('register-password').value;
    
    try {
        const response = await fetch(`${API_URL}/auth/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showMessage('Registration successful! Please login.', 'success');
            document.getElementById('register-form').classList.add('hidden');
            document.getElementById('login-form').classList.remove('hidden');
            registerForm.reset();
        } else {
            showMessage(data.error || 'Registration failed', 'error');
        }
    } catch (error) {
        showMessage('Network error', 'error');
    }
});

taskForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const task = {
        title: document.getElementById('task-title').value,
        description: document.getElementById('task-description').value,
        due_date: document.getElementById('task-due-date').value || null,
        priority: document.getElementById('task-priority').value
    };
    
    try {
        const response = await fetch(`${API_URL}/tasks`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${authToken}`
            },
            body: JSON.stringify(task)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showMessage('Task created successfully!', 'success');
            taskForm.reset();
            loadTasks();
        } else {
            showMessage(data.error || 'Failed to create task', 'error');
        }
    } catch (error) {
        showMessage('Network error', 'error');
    }
});

document.getElementById('logout-btn').addEventListener('click', async () => {
    try {
        await fetch(`${API_URL}/auth/logout`, {
            method: 'POST',
            headers: { 'Authorization': `Bearer ${authToken}` }
        });
    } catch (error) {
        console.error('Logout error:', error);
    }
    
    authToken = null;
    localStorage.removeItem('token');
    showMessage('Logged out successfully', 'success');
    showAuth();
});

document.querySelectorAll('.filter-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentFilter = btn.dataset.filter;
        loadTasks();
    });
});

async function loadTasks() {
    try {
        let url = `${API_URL}/tasks`;
        if (currentFilter !== 'all') {
            url += `?status=${currentFilter}`;
        }
        
        const response = await fetch(url, {
            headers: { 'Authorization': `Bearer ${authToken}` }
        });
        
        const data = await response.json();
        
        if (response.ok) {
            displayTasks(data.tasks);
        } else {
            if (response.status === 401) {
                showMessage('Session expired. Please login again.', 'error');
                showAuth();
            } else {
                showMessage('Failed to load tasks', 'error');
            }
        }
    } catch (error) {
        showMessage('Network error', 'error');
    }
}

function displayTasks(tasks) {
    if (tasks.length === 0) {
        tasksContainer.innerHTML = '<p style="text-align: center; color: #888;">No tasks yet. Create one above!</p>';
        return;
    }
    
    tasksContainer.innerHTML = tasks.map(task => {
        const dueDate = task.due_date ? new Date(task.due_date).toLocaleDateString() : 'No due date';
        const nextStatus = getNextStatus(task.status);
        
        return `
            <div class="task-card">
                <div class="task-header">
                    <h3 class="task-title">${escapeHtml(task.title)}</h3>
                    <span class="task-priority priority-${task.priority}">${task.priority}</span>
                </div>
                ${task.description ? `<p class="task-description">${escapeHtml(task.description)}</p>` : ''}
                <div class="task-meta">
                    <span class="status-badge status-${task.status}">${formatStatus(task.status)}</span>
                    <span>📅 ${dueDate}</span>
                </div>
                <div class="task-actions">
                    <button class="btn-status" onclick="updateTaskStatus(${task.id}, '${nextStatus}')">
                        ${nextStatus === 'done' ? 'Complete' : nextStatus === 'inprogress' ? 'Start' : 'Reset'}
                    </button>
                    <button class="btn-delete" onclick="deleteTask(${task.id})">Delete</button>
                </div>
            </div>
        `;
    }).join('');
}

function getNextStatus(currentStatus) {
    const statusFlow = { 'todo': 'inprogress', 'inprogress': 'done', 'done': 'todo' };
    return statusFlow[currentStatus];
}

function formatStatus(status) {
    const statusMap = { 'todo': 'To Do', 'inprogress': 'In Progress', 'done': 'Done' };
    return statusMap[status] || status;
}

async function updateTaskStatus(taskId, newStatus) {
    try {
        const response = await fetch(`${API_URL}/tasks/${taskId}`, {
            method: 'PATCH',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${authToken}`
            },
            body: JSON.stringify({ status: newStatus })
        });
        
        if (response.ok) {
            showMessage('Task updated!', 'success');
            loadTasks();
        } else {
            showMessage('Failed to update task', 'error');
        }
    } catch (error) {
        showMessage('Network error', 'error');
    }
}

async function deleteTask(taskId) {
    if (!confirm('Are you sure you want to delete this task?')) return;
    
    try {
        const response = await fetch(`${API_URL}/tasks/${taskId}`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${authToken}` }
        });
        
        if (response.ok) {
            showMessage('Task deleted!', 'success');
            loadTasks();
        } else {
            showMessage('Failed to delete task', 'error');
        }
    } catch (error) {
        showMessage('Network error', 'error');
    }
}

function showMessage(text, type) {
    messageDiv.textContent = text;
    messageDiv.className = `message ${type}`;
    messageDiv.classList.remove('hidden');
    
    setTimeout(() => {
        messageDiv.classList.add('hidden');
    }, 3000);
}

function showApp() {
    authSection.classList.add('hidden');
    appSection.classList.remove('hidden');
}

function showAuth() {
    authSection.classList.remove('hidden');
    appSection.classList.add('hidden');
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

if (authToken) {
    showApp();
    loadTasks();
} else {
    showAuth();
}

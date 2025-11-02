// PrintSmart Developer Testing Interface
const API_BASE = 'http://localhost:8000';
let accessToken = localStorage.getItem('accessToken');
let refreshToken = localStorage.getItem('refreshToken');

// Initialize the app
document.addEventListener('DOMContentLoaded', function() {
    updateAuthStatus();
    if (accessToken) {
        loadFilesForJobs();
        listFiles();
        listJobs();
    }
});

// Tab switching
function showTab(tabName) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    // Show selected tab
    document.getElementById(tabName + '-tab').classList.add('active');
    event.target.classList.add('active');
}

// Authentication functions
async function register() {
    const name = document.getElementById('reg-name').value;
    const email = document.getElementById('reg-email').value;
    const password = document.getElementById('reg-password').value;

    try {
        const response = await fetch(`${API_BASE}/auth/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ name, email, password }),
        });

        const data = await response.json();
        const resultDiv = document.getElementById('reg-result');

        if (response.ok) {
            resultDiv.className = 'result success';
            resultDiv.textContent = `Registration successful!\nUser ID: ${data.id}\nEmail: ${data.email}`;
        } else {
            resultDiv.className = 'result error';
            resultDiv.textContent = `Registration failed: ${JSON.stringify(data, null, 2)}`;
        }
    } catch (error) {
        document.getElementById('reg-result').className = 'result error';
        document.getElementById('reg-result').textContent = `Error: ${error.message}`;
    }
}

async function login() {
    const email = document.getElementById('login-email').value;
    const password = document.getElementById('login-password').value;

    try {
        const response = await fetch(`${API_BASE}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ email, password }),
        });

        const data = await response.json();
        const resultDiv = document.getElementById('login-result');

        if (response.ok) {
            accessToken = data.access_token;
            refreshToken = data.refresh_token;
            localStorage.setItem('accessToken', accessToken);
            localStorage.setItem('refreshToken', refreshToken);

            resultDiv.className = 'result success';
            resultDiv.textContent = `Login successful!\nToken type: ${data.token_type}`;
            updateAuthStatus();

            // Load data for other tabs
            loadFilesForJobs();
            listFiles();
            listJobs();
        } else {
            resultDiv.className = 'result error';
            resultDiv.textContent = `Login failed: ${JSON.stringify(data, null, 2)}`;
        }
    } catch (error) {
        document.getElementById('login-result').className = 'result error';
        document.getElementById('login-result').textContent = `Error: ${error.message}`;
    }
}

async function logout() {
    if (!accessToken) {
        alert('Not logged in');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/auth/logout`, {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${accessToken}`,
            },
        });

        const data = await response.json();
        const resultDiv = document.getElementById('token-result');

        if (response.ok) {
            accessToken = null;
            refreshToken = null;
            localStorage.removeItem('accessToken');
            localStorage.removeItem('refreshToken');

            resultDiv.className = 'result success';
            resultDiv.textContent = data.msg || 'Logged out successfully';
            updateAuthStatus();

            // Clear data
            document.getElementById('files-list').innerHTML = '';
            document.getElementById('jobs-list').innerHTML = '';
            document.getElementById('job-file-select').innerHTML = '<option value="">Select a file...</option>';
        } else {
            resultDiv.className = 'result error';
            resultDiv.textContent = `Logout failed: ${JSON.stringify(data, null, 2)}`;
        }
    } catch (error) {
        document.getElementById('token-result').className = 'result error';
        document.getElementById('token-result').textContent = `Error: ${error.message}`;
    }
}

function checkToken() {
    const resultDiv = document.getElementById('token-result');
    if (accessToken) {
        // Decode token (simple decode, not verify)
        try {
            const payload = JSON.parse(atob(accessToken.split('.')[1]));
            resultDiv.className = 'result info';
            resultDiv.textContent = `Token valid\nExpires: ${new Date(payload.exp * 1000).toLocaleString()}\nUser ID: ${payload.sub}\nRole: ${payload.role}`;
        } catch (e) {
            resultDiv.className = 'result error';
            resultDiv.textContent = 'Invalid token format';
        }
    } else {
        resultDiv.className = 'result error';
        resultDiv.textContent = 'No access token found';
    }
}

function updateAuthStatus() {
    const statusDiv = document.getElementById('auth-status');
    if (accessToken) {
        statusDiv.textContent = 'Logged in';
        statusDiv.style.color = '#28a745';
    } else {
        statusDiv.textContent = 'Not logged in';
        statusDiv.style.color = '#dc3545';
    }
}

// File management functions
async function uploadFile() {
    if (!accessToken) {
        alert('Please login first');
        return;
    }

    const fileInput = document.getElementById('file-input');
    const file = fileInput.files[0];

    if (!file) {
        alert('Please select a file');
        return;
    }

    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch(`${API_BASE}/files/upload`, {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${accessToken}`,
            },
            body: formData,
        });

        const data = await response.json();
        const resultDiv = document.getElementById('upload-result');

        if (response.ok) {
            resultDiv.className = 'result success';
            resultDiv.textContent = `File uploaded successfully!\nFile ID: ${data.id}\nName: ${data.file_name}\nSize: ${data.size} bytes`;
            listFiles(); // Refresh file list
            loadFilesForJobs(); // Update job creation options
        } else {
            resultDiv.className = 'result error';
            resultDiv.textContent = `Upload failed: ${JSON.stringify(data, null, 2)}`;
        }
    } catch (error) {
        document.getElementById('upload-result').className = 'result error';
        document.getElementById('upload-result').textContent = `Error: ${error.message}`;
    }
}

async function listFiles() {
    if (!accessToken) {
        alert('Please login first');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/files/`, {
            headers: {
                'Authorization': `Bearer ${accessToken}`,
            },
        });

        const files = await response.json();
        const filesListDiv = document.getElementById('files-list');

        if (response.ok) {
            if (files.length === 0) {
                filesListDiv.innerHTML = '<p>No files uploaded yet.</p>';
            } else {
                filesListDiv.innerHTML = files.map(file => `
                    <div class="file-item">
                        <strong>${file.file_name}</strong><br>
                        Size: ${file.size} bytes<br>
                        Type: ${file.mime_type}<br>
                        Uploaded: ${new Date(file.uploaded_at).toLocaleString()}<br>
                        Status: ${file.status}<br>
                        <button onclick="deleteFile('${file.id}')" class="delete-btn">Delete</button>
                    </div>
                `).join('');
            }
        } else {
            filesListDiv.innerHTML = `<div class="result error">Failed to load files: ${JSON.stringify(files, null, 2)}</div>`;
        }
    } catch (error) {
        document.getElementById('files-list').innerHTML = `<div class="result error">Error: ${error.message}</div>`;
    }
}

async function deleteFile(fileId) {
    if (!confirm('Are you sure you want to delete this file?')) {
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/files/${fileId}`, {
            method: 'DELETE',
            headers: {
                'Authorization': `Bearer ${accessToken}`,
            },
        });

        const data = await response.json();

        if (response.ok) {
            alert('File deleted successfully');
            listFiles();
            loadFilesForJobs();
        } else {
            alert(`Delete failed: ${JSON.stringify(data, null, 2)}`);
        }
    } catch (error) {
        alert(`Error: ${error.message}`);
    }
}

// Job management functions
async function loadFilesForJobs() {
    if (!accessToken) return;

    try {
        const response = await fetch(`${API_BASE}/files/`, {
            headers: {
                'Authorization': `Bearer ${accessToken}`,
            },
        });

        const files = await response.json();
        const select = document.getElementById('job-file-select');

        if (response.ok && files.length > 0) {
            select.innerHTML = '<option value="">Select a file...</option>' +
                files.filter(f => f.status === 'active').map(file =>
                    `<option value="${file.id}">${file.file_name} (${file.mime_type})</option>`
                ).join('');
        }
    } catch (error) {
        console.error('Error loading files for jobs:', error);
    }
}

async function createJob() {
    if (!accessToken) {
        alert('Please login first');
        return;
    }

    const fileId = document.getElementById('job-file-select').value;
    const jobName = document.getElementById('job-name').value;
    const pages = document.getElementById('job-pages').value;
    const copies = document.getElementById('job-copies').value;
    const priority = document.getElementById('job-priority').value;

    if (!fileId) {
        alert('Please select a file');
        return;
    }

    const jobData = {
        file_id: fileId,
        job_name: jobName,
        copies: parseInt(copies),
        priority: priority,
    };

    if (pages) {
        jobData.pages = parseInt(pages);
    }

    try {
        const response = await fetch(`${API_BASE}/jobs/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${accessToken}`,
            },
            body: JSON.stringify(jobData),
        });

        const data = await response.json();
        const resultDiv = document.getElementById('job-result');

        if (response.ok) {
            resultDiv.className = 'result success';
            resultDiv.textContent = `Job created successfully!\nJob ID: ${data.id}\nName: ${data.job_name}\nStatus: ${data.status}`;
            listJobs(); // Refresh job list
        } else {
            resultDiv.className = 'result error';
            resultDiv.textContent = `Job creation failed: ${JSON.stringify(data, null, 2)}`;
        }
    } catch (error) {
        document.getElementById('job-result').className = 'result error';
        document.getElementById('job-result').textContent = `Error: ${error.message}`;
    }
}

async function listJobs() {
    if (!accessToken) {
        alert('Please login first');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/jobs/`, {
            headers: {
                'Authorization': `Bearer ${accessToken}`,
            },
        });

        const jobs = await response.json();
        const jobsListDiv = document.getElementById('jobs-list');

        if (response.ok) {
            if (jobs.length === 0) {
                jobsListDiv.innerHTML = '<p>No print jobs created yet.</p>';
            } else {
                jobsListDiv.innerHTML = jobs.map(job => `
                    <div class="job-item">
                        <strong>${job.job_name}</strong><br>
                        Status: <span class="status-${job.status}">${job.status}</span><br>
                        Priority: ${job.priority}<br>
                        Copies: ${job.copies}<br>
                        Created: ${new Date(job.created_at).toLocaleString()}<br>
                        ${job.completed_at ? `Completed: ${new Date(job.completed_at).toLocaleString()}<br>` : ''}
                        <button onclick="viewJob('${job.id}')" style="background: #17a2b8;">View Details</button>
                        ${(job.status === 'pending' || job.status === 'processing') ?
                            `<button onclick="cancelJob('${job.id}')" class="cancel-btn">Cancel</button>` : ''}
                    </div>
                `).join('');
            }
        } else {
            jobsListDiv.innerHTML = `<div class="result error">Failed to load jobs: ${JSON.stringify(jobs, null, 2)}</div>`;
        }
    } catch (error) {
        document.getElementById('jobs-list').innerHTML = `<div class="result error">Error: ${error.message}</div>`;
    }
}

async function viewJob(jobId) {
    try {
        const response = await fetch(`${API_BASE}/jobs/${jobId}`, {
            headers: {
                'Authorization': `Bearer ${accessToken}`,
            },
        });

        const job = await response.json();

        if (response.ok) {
            alert(`Job Details:\n\nID: ${job.id}\nName: ${job.job_name}\nStatus: ${job.status}\nPriority: ${job.priority}\nCopies: ${job.copies}\nPages: ${job.pages || 'N/A'}\nCreated: ${new Date(job.created_at).toLocaleString()}`);
        } else {
            alert(`Failed to load job: ${JSON.stringify(job, null, 2)}`);
        }
    } catch (error) {
        alert(`Error: ${error.message}`);
    }
}

async function cancelJob(jobId) {
    if (!confirm('Are you sure you want to cancel this job?')) {
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/jobs/${jobId}`, {
            method: 'DELETE',
            headers: {
                'Authorization': `Bearer ${accessToken}`,
            },
        });

        const data = await response.json();

        if (response.ok) {
            alert('Job cancelled successfully');
            listJobs();
        } else {
            alert(`Cancel failed: ${JSON.stringify(data, null, 2)}`);
        }
    } catch (error) {
        alert(`Error: ${error.message}`);
    }
}

async function getQueueStatus() {
    if (!accessToken) {
        alert('Please login first');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/jobs/queue/status`, {
            headers: {
                'Authorization': `Bearer ${accessToken}`,
            },
        });

        const data = await response.json();
        const resultDiv = document.getElementById('queue-result');

        if (response.ok) {
            resultDiv.className = 'result info';
            resultDiv.textContent = `Queue Status:\nPending Jobs: ${data.pending_jobs}\nProcessing Jobs: ${data.processing_jobs}\nTotal Active Jobs: ${data.total_active_jobs}`;
        } else {
            resultDiv.className = 'result error';
            resultDiv.textContent = `Failed to get queue status: ${JSON.stringify(data, null, 2)}`;
        }
    } catch (error) {
        document.getElementById('queue-result').className = 'result error';
        document.getElementById('queue-result').textContent = `Error: ${error.message}`;
    }
}
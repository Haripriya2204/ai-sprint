const statusText = document.getElementById('statusText');
const logsText = document.getElementById('logsText');
const deployBtn = document.getElementById('deployBtn');
const errorBtn = document.getElementById('errorBtn');

const BACKEND_URL = 'http://localhost:5000';

async function fetchStatus() {
    try {
        const res = await fetch(`${BACKEND_URL}/status`);
        const data = await res.json();
        statusText.textContent = JSON.stringify(data, null, 2);
    } catch (e) {
        statusText.textContent = 'Error fetching status.';
    }
}

async function fetchLogs() {
    try {
        const res = await fetch(`${BACKEND_URL}/logs`);
        const text = await res.text();
        logsText.textContent = text;
    } catch (e) {
        logsText.textContent = 'Error fetching logs.';
    }
}

deployBtn.onclick = async () => {
    await fetch(`${BACKEND_URL}/deploy`, { method: 'POST' });
    fetchStatus();
    fetchLogs();
};

errorBtn.onclick = async () => {
    await fetch(`${BACKEND_URL}/error`, { method: 'POST' });
    fetchStatus();
    fetchLogs();
};

function refresh() {
    fetchStatus();
    fetchLogs();
}

setInterval(refresh, 3000);
window.onload = refresh;

const BACKEND_BASE = window.__BACKEND_BASE__ || 'http://127.0.0.1:8000';

export async function postJson(path, body) {
    const url = `${BACKEND_BASE}${path}`;
    const response = await fetch(url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
    });
    return response.json();
}

import { renderAskPage } from './Ask.js';
import { renderIngestPage } from './AdminIngest.js';

const root = document.getElementById('app');

function renderHome() {
    root.innerHTML = `
        <h2>Home</h2>
        <p>Use the links above to try the app.</p>
    `;
}

function navigate() {
    const hash = window.location.hash || '#home';
    if (hash === '#ask') {
        renderAskPage(root);
    } else if (hash === '#ingest') {
        renderIngestPage(root);
    } else {
        renderHome();
    }
}

window.addEventListener('hashchange', navigate);
navigate();

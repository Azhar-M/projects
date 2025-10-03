import { postJson } from '../api/client.js';

export function renderIngestPage(rootElement) {
    rootElement.innerHTML = '';
    const heading = document.createElement('h2');
    heading.textContent = 'Admin Ingest';
    const textarea = document.createElement('textarea');
    textarea.rows = 6;
    textarea.cols = 60;
    const button = document.createElement('button');
    button.textContent = 'Ingest';
    const output = document.createElement('pre');

    button.addEventListener('click', async function () {
        const text = textarea.value;
        let items = [];
        try {
            items = JSON.parse(text);
        } catch (err) {
            output.textContent = 'Enter a JSON array of items';
            return;
        }
        const result = await postJson('/api/ingest', { source: 'manual', items });
        output.textContent = JSON.stringify(result, null, 2);
    });

    rootElement.appendChild(heading);
    rootElement.appendChild(textarea);
    rootElement.appendChild(document.createElement('br'));
    rootElement.appendChild(button);
    rootElement.appendChild(output);
}

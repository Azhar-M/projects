import { postJson } from '../api/client.js';

export function renderAskPage(rootElement) {
    rootElement.innerHTML = '';
    const container = document.createElement('div');
    container.className = 'card';

    const heading = document.createElement('h2');
    heading.textContent = 'Ask';
    heading.style.marginTop = '0';

    const textarea = document.createElement('textarea');
    textarea.rows = 6;
    textarea.placeholder = 'Type your question here...';

    const controls = document.createElement('div');
    controls.style.marginTop = '8px';
    const button = document.createElement('button');
    button.textContent = 'Ask';

    const loader = document.createElement('span');
    loader.className = 'loader';
    loader.style.display = 'none';
    loader.id = 'ask-loader';

    const answerBox = document.createElement('div');
    answerBox.className = 'answer-box';
    answerBox.style.display = 'none';

    const answerText = document.createElement('div');
    answerText.id = 'answer-text';

    const sources = document.createElement('div');
    sources.className = 'source-list';

    controls.appendChild(button);
    controls.appendChild(document.createTextNode(' '));
    controls.appendChild(loader);

    answerBox.appendChild(answerText);
    answerBox.appendChild(sources);

    button.addEventListener('click', async function () {
        const question = textarea.value.trim();
        if (!question) return;
        button.disabled = true;
        loader.style.display = 'inline-block';
        answerBox.style.display = 'none';

        try {
            const result = await postJson('/api/ask', { question });
            answerText.textContent = result.answer || JSON.stringify(result);
            if (result.sources && result.sources.length > 0) {
                sources.textContent = 'Sources: ' + result.sources.join(', ');
            } else {
                sources.textContent = '';
            }
            answerBox.style.display = 'block';
        } catch (err) {
            answerText.textContent = 'Error fetching answer.';
            answerBox.style.display = 'block';
        } finally {
            button.disabled = false;
            loader.style.display = 'none';
        }
    });

    container.appendChild(heading);
    container.appendChild(textarea);
    container.appendChild(controls);
    container.appendChild(answerBox);

    rootElement.appendChild(container);
}

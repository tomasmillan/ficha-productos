const API_URL = location.protocol === 'file:' ? 'http://127.0.0.1:8000' : '';

const form = document.getElementById('form-product');
const photoInput = document.getElementById('photo');
const submitButton = document.getElementById('submit-button');
const statusText = document.getElementById('status');
const resultSection = document.getElementById('result');
const resultImage = document.getElementById('result-image');
const resultSheet = document.getElementById('result-sheet');
const historyList = document.getElementById('history-list');

document.getElementById('year').textContent = new Date().getFullYear();

form.addEventListener('submit', async (event) => {
    event.preventDefault();

    const file = photoInput.files[0];
    if (!file) return;

    submitButton.disabled = true;
    statusText.textContent = 'Generando la ficha...';
    resultSheet.innerHTML = '';

    const formData = new FormData();
    formData.append('image', file);

    try {
        const response = await fetch(`${API_URL}/generate_sheet`, {
            method: 'POST',
            body: formData,
            signal: AbortSignal.timeout(60000),
        });
        const data = await response.json();

        if (!response.ok) {
            throw new Error(typeof data.detail === 'string' ? data.detail : 'No se pudo generar la ficha');
        }

        const lines = data.product_sheet
            .split('\n')
            .map((line) => line.replace(/^[-•*]\s*/, '').trim())
            .filter((line) => line);

        const imageUrl = URL.createObjectURL(file);
        resultImage.src = imageUrl;
        lines.forEach((line) => {
            const li = document.createElement('li');
            li.textContent = line;
            resultSheet.appendChild(li);
        });
        resultSection.hidden = false;

        addToHistory(lines[0], imageUrl, lines.slice(1).join(' '));
        statusText.textContent = '';
    } catch (error) {
        statusText.textContent = `Error: ${error.message}`;
    } finally {
        submitButton.disabled = false;
    }
});

function addToHistory(title, imageUrl, sheet) {
    const row = document.createElement('tr');

    const titleCell = document.createElement('td');
    titleCell.textContent = title;

    const imageCell = document.createElement('td');
    const thumbnail = document.createElement('img');
    thumbnail.src = imageUrl;
    thumbnail.alt = title;
    thumbnail.width = 48;
    imageCell.appendChild(thumbnail);

    const sheetCell = document.createElement('td');
    sheetCell.textContent = sheet;

    row.append(titleCell, imageCell, sheetCell);
    historyList.prepend(row);
}
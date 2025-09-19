document.getElementById('upload-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    const fileInput = document.getElementById('pdf-file');
    const file = fileInput.files[0];

    if (!file) {
        alert("Please select a file to upload.");
        return;
    }

    const formData = new FormData();
    formData.append('file', file);

    // Show loading state and hide other sections
    document.getElementById('loading').classList.remove('hidden');
    document.getElementById('results').classList.add('hidden');
    document.getElementById('error').classList.add('hidden');

    try {
        const response = await fetch('http://127.0.0.1:5000/upload-paper', {
            method: 'POST',
            body: formData,
        });

        const data = await response.json();

        if (response.ok) {
            // Update the results section with the data
            document.getElementById('paper-title').innerText = data.title;
            document.getElementById('summary-text').innerText = data.summary;

            const gapsList = document.getElementById('gaps-list');
            gapsList.innerHTML = ''; // Clear previous list
            data.research_gaps.forEach(gap => {
                const li = document.createElement('li');
                li.innerText = gap;
                gapsList.appendChild(li);
            });

            document.getElementById('results').classList.remove('hidden');
        } else {
            document.getElementById('error-message').innerText = data.error || 'An unknown error occurred.';
            document.getElementById('error').classList.remove('hidden');
        }
    } catch (error) {
        document.getElementById('error-message').innerText = 'Failed to connect to the server.';
        document.getElementById('error').classList.remove('hidden');
    } finally {
        document.getElementById('loading').classList.add('hidden');
    }
});

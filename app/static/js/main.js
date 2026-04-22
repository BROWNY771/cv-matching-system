document.getElementById('uploadForm').onsubmit = async (e) => {
    e.preventDefault();
    const btn = document.getElementById('btnSubmit');
    const resultDiv = document.getElementById('result');
    
    btn.innerText = "Analyse en cours...";
    const formData = new FormData(e.target);

    const response = await fetch('/analyze', {
        method: 'POST',
        body: formData
    });

    const data = await response.json();
    
    btn.innerText = "Analyser le Match";
    resultDiv.classList.remove('hidden');
    document.getElementById('scoreValue').innerText = data.match_score;
    document.getElementById('scoreMessage').innerText = data.message;
};
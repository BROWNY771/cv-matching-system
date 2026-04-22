import requests

url = "http://127.0.0.1:5000/analyze"
file_path = "data/sample_cvs/ton_cv_test.pdf" # Assure-toi d'avoir un PDF ici

with open(file_path, 'rb') as f:
    files = {'cv_file': f}
    data = {'job_description': 'Nous cherchons un développeur Python et Flask.'}
    response = requests.post(url, files=files, data=data)

print(response.json())
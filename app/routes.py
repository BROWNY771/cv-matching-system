from flask import render_template, request, jsonify
from app.services.pdf_extractor import extract_text_from_pdf
from ml.preprocess import clean_text
from ml.similarity import calculate_match
from app.database.models import db, Analysis
import os

# On récupère l'instance de l'app
from flask import current_app as app

@app.route('/')
def index():
    return render_template('index.html') # <--- Vérifie que cette ligne est bien indentée

@app.route('/analyze', methods=['POST'])
def analyze():
    # 1. Vérifier si un fichier est présent
    if 'cv_file' not in request.files:
        return jsonify({"error": "Aucun fichier CV envoyé"}), 400
    
    file = request.files['cv_file']
    job_description = request.form.get('job_description', '')

    if file.filename == '':
        return jsonify({"error": "Nom de fichier vide"}), 400

    if file and job_description:
        # Chemin de sauvegarde
        upload_path = os.path.join('data/sample_cvs', file.filename)
        file.save(upload_path)

        # Extraction et Nettoyage
        raw_cv_text = extract_text_from_pdf(upload_path)
        cv_cleaned = clean_text(raw_cv_text)
        job_cleaned = clean_text(job_description)

        # Calcul du score
        score = calculate_match(cv_cleaned, job_cleaned)

        # Sauvegarde en Base de Données
        new_analysis = Analysis(
            candidate_name=file.filename,
            job_title="Analyse automatique",
            match_score=score
        )
        db.session.add(new_analysis)
        db.session.commit()

        return jsonify({
            "status": "success",
            "match_score": score,
            "message": f"Le CV correspond à {score}% à l'offre."
        })

    return jsonify({"error": "Données incomplètes"}), 400
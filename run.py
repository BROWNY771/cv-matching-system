from app import create_app
import os

app = create_app()

if __name__ == "__main__":
    # S'assurer que le dossier de stockage existe
    if not os.path.exists('data/sample_cvs'):
        os.makedirs('data/sample_cvs')
        
    app.run(debug=True)
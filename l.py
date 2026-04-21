import os
import shutil
from pathlib import Path

def trier_fichiers(dossier_source):
    # Définition des extensions par catégorie
    extensions = {
        "Photos": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".heic", ".raw"],
        "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm"],
        "Messages_Docs": [".txt", ".json", ".csv", ".pdf", ".docx", ".html"]
    }

    # Conversion du chemin en objet Path
    chemin_source = Path(dossier_source)

    if not chemin_source.exists():
        print(f"Erreur : Le dossier '{dossier_source}' n'existe pas.")
        return

    print(f"Début du tri dans : {dossier_source}...")
    
    compteur = 0

    # Parcourir tous les fichiers du dossier
    for fichier in chemin_source.iterdir():
        # Ignorer les dossiers, on ne traite que les fichiers
        if fichier.is_file():
            extension = fichier.suffix.lower()
            deplace = False

            for categorie, list_ext in extensions.items():
                if extension in list_ext:
                    # Créer le dossier de destination s'il n'existe pas
                    dossier_dest = chemin_source / categorie
                    dossier_dest.mkdir(exist_ok=True)

                    # Déplacer le fichier
                    try:
                        shutil.move(str(fichier), str(dossier_dest / fichier.name))
                        deplace = True
                        compteur += 1
                    except Exception as e:
                        print(f"Erreur lors du déplacement de {fichier.name}: {e}")
                    break
            
            # Optionnel : Mettre les fichiers inconnus dans un dossier "Autres"
            if not deplace:
                dossier_autres = chemin_source / "Autres"
                dossier_autres.mkdir(exist_ok=True)
                shutil.move(str(fichier), str(dossier_autres / fichier.name))

    print(f"✅ Tri terminé ! {compteur} fichiers ont été déplacés.")

# --- CONFIGURATION ---
# Remplacez le chemin ci-dessous par le chemin de votre dossier à trier
mon_dossier = "C:/Users/Nom/Downloads/MonDossierVrac" 
# trier_fichiers(mon_dossier)

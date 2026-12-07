# Guide simple pour FolderTidy

## À quoi sert ce projet ?
FolderTidy est un petit outil qui range automatiquement les fichiers d'un dossier (comme **Téléchargements** ou **Bureau**) dans des sous-dossiers :
- **Images** (`.jpg`, `.png`, `.gif`...)
- **Documents** (`.pdf`, `.docx`, `.txt`...)
- **Videos** (`.mp4`, `.mov`...)
- **Audio** (`.mp3`, `.wav`...)
- **Archives** (`.zip`, `.rar`...)
- **Code** (`.py`, `.js`, `.html`...)
- **Other** (tout le reste)

## Comment s'en servir ?
1. Ouvrir un terminal dans le dossier du projet.
2. Tester sans rien déplacer (mode aperçu) :
   `python3 foldertidy.py ~/Downloads --dry-run`
3. Lancer le vrai rangement :
   `python3 foldertidy.py ~/Downloads`

Si un fichier porte déjà le même nom, l'outil le renomme automatiquement (`photo_1.jpg`) pour ne rien écraser.

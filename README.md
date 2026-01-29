# India-meal

A minimalist Windows app that lets you browse **10 great Indian recipes** with a simple picture for each meal.

## Controls
- **Left / Right arrows**: switch recipes
- Buttons: Previous / Next
- **Esc**: quit

## Run (dev)
```bash
python -m pip install -r requirements.txt
python src/india_meal.py
```

## Build Windows EXE
```powershell
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py -m pip install pyinstaller
py -m PyInstaller --onefile --windowed --name IndiaMeal src\india_meal.py
```

Output:
- `dist\IndiaMeal.exe`

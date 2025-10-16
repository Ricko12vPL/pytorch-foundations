# Conda - Instrukcja Użycia

## ✅ Conda jest zainstalowana!

**Lokalizacja:** `C:\Users\ASUS\Anaconda3\`
**Wersja:** conda 25.5.1
**Python:** 3.11.13

---

## 🎯 Problem który był

PowerShell nie widział komendy `conda` mimo że Anaconda była zainstalowana.

## ✅ Co zostało naprawione

1. Zainicjalizowałem conda dla PowerShell: `conda init powershell`
2. Utworzyłem środowisko `pytorch101` z Python 3.11

---

## 🚀 Jak używać (Metoda 1 - Po restarcie PowerShell)

### WAŻNE: Zrestartuj PowerShell!

**Zamknij** obecne okno PowerShell i **otwórz nowe**. Po restarcie conda będzie działać.

### Aktywacja środowiska:
```powershell
conda activate pytorch101
```

### Sprawdź wersję Pythona:
```powershell
python --version
# Powinno pokazać: Python 3.11.13
```

### Zainstaluj PyTorch:
```powershell
# CPU only
conda install pytorch cpuonly -c pytorch

# LUB z CUDA (GPU)
conda install pytorch pytorch-cuda=12.1 -c pytorch -c nvidia
```

### Deaktywacja środowiska:
```powershell
conda deactivate
```

---

## 🔧 Jak używać (Metoda 2 - Bez restartu, pełna ścieżka)

Jeśli nie chcesz restartować PowerShell, użyj pełnych ścieżek:

### Aktywacja przez pełną ścieżkę:
```powershell
C:\Users\ASUS\Anaconda3\Scripts\activate.bat pytorch101
```

### Uruchom Python:
```powershell
C:\Users\ASUS\Anaconda3\envs\pytorch101\python.exe
```

### Zainstaluj pakiet:
```powershell
C:\Users\ASUS\Anaconda3\envs\pytorch101\Scripts\pip.exe install numpy
```

---

## 📋 Podstawowe komendy conda

| Komenda | Opis |
|---------|------|
| `conda env list` | Lista wszystkich środowisk |
| `conda activate pytorch101` | Aktywuj środowisko pytorch101 |
| `conda deactivate` | Deaktywuj aktualne środowisko |
| `conda install numpy` | Zainstaluj pakiet numpy |
| `conda list` | Lista zainstalowanych pakietów |
| `conda create -n myenv python=3.11` | Utwórz nowe środowisko |
| `conda remove -n myenv --all` | Usuń środowisko |
| `conda update conda` | Aktualizuj conda |

---

## 🐍 Praca z środowiskiem pytorch101

### Sprawdź aktywne środowisko:
```powershell
conda info --envs
# Gwiazdka (*) pokazuje aktywne środowisko
```

### Lista pakietów w środowisku:
```powershell
conda activate pytorch101
conda list
```

### Instalacja PyTorch dla GPU (RTX 4050):
```powershell
conda activate pytorch101

# PyTorch z CUDA 12.1
conda install pytorch torchvision torchaudio pytorch-cuda=12.1 -c pytorch -c nvidia

# Weryfikacja GPU
python -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

### Instalacja dodatkowych pakietów:
```powershell
conda activate pytorch101

# Podstawowe pakiety data science
conda install numpy pandas matplotlib jupyter

# LUB przez pip
pip install numpy pandas matplotlib jupyter
```

---

## 🔍 Rozwiązywanie problemów

### Problem: "conda: The term 'conda' is not recognized"
**Rozwiązanie:**
1. Zrestartuj PowerShell
2. Jeśli dalej nie działa, uruchom ponownie:
   ```powershell
   C:\Users\ASUS\Anaconda3\Scripts\conda.exe init powershell
   ```
3. Zrestartuj PowerShell ponownie

### Problem: PowerShell blokuje uruchamianie skryptów
**Objaw:**
```
cannot be loaded because running scripts is disabled on this system
```

**Rozwiązanie (uruchom jako Administrator):**
```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Problem: Środowisko nie aktywuje się
**Rozwiązanie - użyj cmd.exe zamiast PowerShell:**
```cmd
C:\Users\ASUS\Anaconda3\Scripts\activate.bat pytorch101
```

### Problem: Chcę użyć Python 3.13 zamiast 3.11
```powershell
conda create -n pytorch113 python=3.13 -y
conda activate pytorch113
```

---

## 📦 Export środowiska (do przeniesienia na inny komputer)

### Eksport listy pakietów:
```powershell
conda activate pytorch101
conda env export > environment.yml
```

### Import na innym komputerze:
```powershell
conda env create -f environment.yml
```

---

## 🗑️ Usuwanie środowiska

```powershell
# Deaktywuj jeśli aktywne
conda deactivate

# Usuń środowisko
conda remove -n pytorch101 --all
```

---

## ✨ Szybkie uruchomienie (po restarcie PowerShell)

```powershell
# 1. Aktywuj środowisko
conda activate pytorch101

# 2. Uruchom Python
python

# 3. Test
import sys
print(sys.version)  # Powinno pokazać 3.11.13
exit()

# 4. Zainstaluj PyTorch jeśli potrzebne
conda install pytorch torchvision torchaudio cpuonly -c pytorch
```

---

## 📚 Więcej informacji

- **Dokumentacja Conda:** https://docs.conda.io/
- **PyTorch:** https://pytorch.org/get-started/locally/
- **Anaconda Cheat Sheet:** https://docs.conda.io/projects/conda/en/latest/user-guide/cheatsheet.html

---

## ⚠️ Ważne uwagi

1. **Zawsze aktywuj środowisko** przed instalacją pakietów:
   ```powershell
   conda activate pytorch101
   ```

2. **Unikaj mieszania conda i pip** w tym samym środowisku (preferuj conda)

3. **Regularnie aktualizuj conda:**
   ```powershell
   conda update -n base -c defaults conda
   ```

4. **Środowisko base** - nie instaluj w nim pakietów projektu, twórz nowe środowiska

---

## 🎓 Przykładowy workflow

```powershell
# 1. Otwórz PowerShell (nowe okno!)
# 2. Aktywuj środowisko
conda activate pytorch101

# 3. Sprawdź Pythona
python --version

# 4. Stwórz nowy plik
echo "print('Hello from pytorch101!')" > test.py

# 5. Uruchom
python test.py

# 6. Deaktywuj
conda deactivate
```

---

**Gotowe! Twoje środowisko pytorch101 jest gotowe do użycia. Zrestartuj PowerShell i możesz zaczynać! 🚀**

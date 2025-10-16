# PyTorch Foundations - Środowisko

## ✅ Status: Gotowe do użycia!

Środowisko conda `pytorch101` z Python 3.11.13 zostało utworzone.

---

## 🚀 Szybki start

### Metoda 1: Przez skrypt (najłatwiejsze)
Kliknij dwukrotnie na plik:
```
aktywuj_pytorch101.bat
```

### Metoda 2: Przez PowerShell (ZRESTARTUJ POWERSHELL NAJPIERW!)
```powershell
# Zamknij i otwórz nowe okno PowerShell, potem:
conda activate pytorch101
```

---

## 📋 Co dalej?

### Zainstaluj PyTorch

**Dla CPU:**
```powershell
conda activate pytorch101
conda install pytorch cpuonly -c pytorch
```

**Dla GPU (RTX 4050 + CUDA 13.0):**
```powershell
conda activate pytorch101
conda install pytorch pytorch-cuda=12.1 -c pytorch -c nvidia

# Sprawdź czy GPU działa
python -c "import torch; print('CUDA:', torch.cuda.is_available())"
```

### Zainstaluj Jupyter Notebook
```powershell
conda activate pytorch101
conda install jupyter
jupyter notebook
```

---

## 📚 Dokumentacja

**Szczegółowa instrukcja:** `CONDA_INSTRUKCJA.md`

Zawiera:
- Podstawowe komendy conda
- Rozwiązywanie problemów
- Zaawansowane użycie
- Export/import środowisk

---

## 🔍 Weryfikacja

```powershell
# Sprawdź środowiska
conda env list

# Powinieneś zobaczyć:
# pytorch101             C:\Users\ASUS\Anaconda3\envs\pytorch101
```

---

## ⚠️ WAŻNE

**Jeśli PowerShell nie widzi `conda`:**
1. **ZRESTARTUJ** PowerShell (zamknij i otwórz nowe okno)
2. Uruchomiłem `conda init powershell` - wymaga restartu

---

## 📞 Pomoc

Jeśli masz problemy, sprawdź `CONDA_INSTRUKCJA.md` (sekcja "Rozwiązywanie problemów")

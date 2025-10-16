@echo off
echo ========================================
echo Aktywacja środowiska pytorch101
echo ========================================
echo.

REM Aktywuj środowisko conda
call C:\Users\ASUS\Anaconda3\Scripts\activate.bat pytorch101

REM Sprawdź wersję Pythona
echo Python version:
python --version
echo.

REM Informacja
echo ========================================
echo Środowisko pytorch101 aktywne!
echo ========================================
echo.
echo Możesz teraz:
echo   - uruchomić python: python
echo   - zainstalować pakiety: conda install nazwa_pakietu
echo   - zainstalować PyTorch: conda install pytorch cpuonly -c pytorch
echo.
echo Aby wyjść, zamknij to okno lub wpisz: exit
echo.

REM Pozostaw okno otwarte w środowisku
cmd /k

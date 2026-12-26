# SIP Warszawa

Nieoficjalny, hobbystyczny symulator systemu informacji pasażerskiej: sterownik, wyświetlacz wewnętrzny i tablica boczna.
Projekt nie jest powiązany z ZTM, WTP ani MZA.

## Uruchomienie

- Z Pythonem 3.7+: `python sip.py`
- Plik .exe: uruchom `zbuduj.bat` (wynik w folderze `dist`) albo pobierz go z zakładki Actions → EXE.

Po starcie otwiera się sterownik. Na innym urządzeniu w tej samej sieci wpisz adres pokazany w konsoli
(tablica boczna: ten sam adres z dopiskiem `/boczny`). Podgląd widzi każdy w tej sieci, sterować można tylko z komputera z programem.

## Dane

Rozkłady: ZTM Warszawa oraz GTFS z mkuran.pl (stan z grudnia 2026). Warunki i źródła: `ATTRIBUTIONS.txt`.
Dzielnice na tablicy bocznej są przybliżone.

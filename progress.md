# Progress Log - Auto Shutdown Downloader

## 19. apríl 2026

### Vykonané zmeny:
- **Konverzia na .exe:** Aplikácia bola úspešne skompilovaná do jedného spustiteľného súboru pomocou `PyInstaller`.
- **Sledovanie súborov:** Pridaná vizuálna spätná väzba, ktorá zobrazuje názov aktuálne detegovaného `.part` (Firefox) alebo `.crdownload` (Chrome/Edge) súboru.
- **Výber priečinka:** Implementovaná možnosť manuálne zmeniť sledovaný priečinok priamo cez GUI aplikácie.
- **Perzistencia nastavení:** Pridaný konfiguračný súbor `config.txt`, do ktorého sa ukladá zvolená cesta, aby zostala predvolená aj po reštarte aplikácie.
- **Sledovanie progresu:**
    - Pridaný výpočet a zobrazenie **aktuálnej rýchlosti sťahovania** (MB/s).
    - Pridané zobrazenie **množstva už stiahnutých dát**.
    - Automatické formátovanie jednotiek (B, KB, MB, GB).
- **Vylepšenie UI:**
    - Okno aplikácie bolo zväčšené na 480x380 px.
    - Status label teraz dynamicky zobrazuje informácie o sťahovaní v reálnom čase.
    - Pridané automatické zalamovanie textu pre dlhé názvy súborov.

### Aktuálny stav:
Aplikácia je plne funkčná v podobe prenosného `.exe` súboru v priečinku `dist/`. Podporuje Firefox aj prehliadače založené na Chromium.

### 23. apríl 2026
- **Odstránená potvrdenie:** Po dokončení downloadu sa PC automaticky vypne bez potvrdzovacej otázky (po 10 sekundách).
- **Dark mode:** Kompletné prerobenie UI na dark mode (pozadie #1e1e1e, biele texty).
- **Odstránený titulkový pruh:** Window manager je teraz custom (overrideredirect).
- **Posúvanie okna:** Možnosť posúvať okno ťahaním za text "Auto Shutdown".
- **Tlačidlo zatvorenia:** Pridané tlačidlo ✕ na zatvorenie aplikácie.
- **Otvorenie v strede:** Okno sa automaticky otvára v strede obrazovky.

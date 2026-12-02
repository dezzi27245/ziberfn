# config.py
# Profesjonalna konfiguracja skryptu Epic Games Checker

class Config:
    # --- Ścieżki do plików ---
    COMBO_FILE = "combo.txt"       # Plik wejściowy z kontami (email:haslo)
    HITS_FILE = "hits.txt"         # Plik wynikowy dla działających kont
    NOHITS_FILE = "nohits.txt"     # Plik wynikowy dla niedziałających kont
    
    # --- Ustawienia przeglądarki ---
    HEADLESS = True                # True = brak okna przeglądarki (szybsze na VPS), False = widoczne okno (debugging)
    USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    
    # --- Ustawienia logowania ---
    LOGIN_URL = "https://www.epicgames.com/idn/login/"
    SLEEP_TIME_AFTER_LOGIN = 5     # Czas oczekiwania po kliknięciu logowania (sekundy)
    
    # --- Ustawienia wydajności ---
    MAX_CONCURRENT_TASKS = 5       # Liczba równoległych sprawdzeń (nie stawiaj za wysoko, bo VPS się zawali)
    RETRY_ON_ERROR = True          # Czy próbować ponownie przy błędzie sieciowym?
    MAX_RETRIES = 3                # Maksymalna liczba retry'ów
    
    # --- Logowanie ---
    LOG_LEVEL = "INFO"             # INFO, DEBUG, ERROR

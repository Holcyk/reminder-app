from datetime import datetime

def show_manual() -> None:

  manual_text = """
==================================================
        INSTRUKCJA OBSŁUGI (MANUAL)
==================================================
Program służy do zarządzania przypomnieniami z podziałem
na użytkowników i kategorie. Dane zapisują się automatycznie.

GŁÓWNE MENU:
  1 - Przypomnienia: dodawanie, edycja, usuwanie i filtrowanie
      (wszystkie, na dzisiaj, na przyszły tydzień, zaległe, po kategorii).
  2 - Kategorie: dodawanie, usuwanie i wyświetlanie kategorii.
  3 - Użytkownicy: tworzenie nowego konta lub przełączenie użytkownika.
      (Każdy użytkownik widzi wyłącznie własne przypomnienia i kategorie.)
  4 - Pomoc (ten manual).
  0 - Wyjście z programu.

WYMAGANE FORMATY DANYCH:
  - Data:    RRRR-MM-DD  (np. 2027-01-15)
  - Godzina: GG:MM       (np. 14:30)
  - ID:      liczba całkowita wyświetlana obok przypomnienia

WSKAZÓWKA:
  Jeśli usuniesz kategorię, przypomnienia z tej kategorii nie znikną
  – ich kategoria zmieni się na "brak".
==================================================
"""
  print(manual_text)

def prompt_date(prompt_text: str) -> str:
    while True:
        input_date = input(prompt_text).strip()
        try:
            datetime.strptime(input_date, "%Y-%m-%d")
            return input_date
        except ValueError:
            print("Data została podana w złym formacie, wpisz ją jeszcze raz")

def prompt_time(prompt_text: str) -> str:
    while True:
        input_time = input(prompt_text).strip()
        try:
            datetime.strptime(input_time, "%H:%M")
            return input_time
        except ValueError:
            print("Czas został podany w złym formacie, wpisz go jeszcze raz")

def prompt_int(prompt_text: str) -> int:
    while True:
        input_int = input(prompt_text).strip()
        try:
            return int(input_int)
        except ValueError:
            print("Podaj liczbę całkowitą!")

def print_reminders(reminders : list[dict]) -> None:
    if not reminders:
        print("Brak przypomnień do wyświetlenia")
        return
    else:
        print("------- LISTA PRZYPOMNIEŃ -------")
        print()

        for reminder in reminders:
            print(f"ID przypomnienia: {reminder.get('id')} | Nazwa: {reminder.get('title')} | Data: {reminder.get('date')} | Czas: {reminder.get('time')} | Kategoria: {reminder.get('category', 'Brak')}")
            print(f"Opis: {reminder.get('description') or 'Brak'}")
            print()


if __name__ == "__main__":
    show_manual()
    data_uzytkownika = prompt_date("Podaj datę w formacie RRRR-MM-DD (np. 2027-01-15): ")
    godzina = prompt_time("Podaj czas w formacie GG:MM (np. 14:30): ")
    nr_id = prompt_int("Podaj liczbę całkowitą (np. 1): ")
    print(f"Zapisano: {data_uzytkownika} {godzina}, ID={nr_id}")

    print_reminders(reminders=[{
          "id": 1,
          "title": "Oddać projekt z Pythona",
          "date": "2027-01-15",
          "time": "23:59",
          "category": "studia",
          "description": "Wysłać link do repozytorium"},
        {
            "id": 2,
            "title": "Wrócić do Wrocławia",
            "date": "2027-01-12",
            "time": "15:30",
            "category": "studia",
            "description": ""
        }
    ])
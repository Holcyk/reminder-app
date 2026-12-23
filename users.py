"""Zarządzanie użytkownikami aplikacji przypomnień: tworzenie, sprawdzanie, przełączanie i usuwanie."""

MIN_USERNAME_LENGTH = 2
MAX_USERNAME_LENGTH = 20
ALLOWED_SPECIAL_CHARS = "_-"
USER_LIST_FIELDS = ("categories", "reminders")


def empty_user_data() -> dict:
    """Zwraca strukturę danych nowego użytkownika z pustymi listami."""
    return {"categories": [], "reminders": []}


def _repair_user(user_data) -> dict:
    """Zwraca poprawny słownik użytkownika, uzupełniając brakujące lub uszkodzone listy."""
    if not isinstance(user_data, dict):
        return empty_user_data()
    for field in USER_LIST_FIELDS:
        if not isinstance(user_data.get(field), list):
            user_data[field] = []
    return user_data


def _get_users(data: dict) -> dict:
    """Zwraca słownik data["users"] albo pusty słownik, gdy struktura jest niepoprawna."""
    if not isinstance(data, dict):
        return {}
    users = data.get("users")
    return users if isinstance(users, dict) else {}


def ensure_data_structure(data: dict) -> dict:
    """Uzupełnia brakujące lub uszkodzone elementy struktury danych.

    Gwarantuje, że data["users"] jest słownikiem, a każdy użytkownik ma listy
    "categories" i "reminders". Poprawne dane zostają bez zmian.
    Gdy data nie jest słownikiem (np. None), zwraca nowy obiekt {"users": {}},
    dlatego wynik należy przypisać: data = ensure_data_structure(data).
    """
    if not isinstance(data, dict):
        data = {}
    if not isinstance(data.get("users"), dict):
        data["users"] = {}
    for name in list(data["users"]):
        data["users"][name] = _repair_user(data["users"][name])
    return data


def normalize_username(username: str) -> str:
    """Usuwa białe znaki z początku i końca nazwy oraz zamienia litery na małe."""
    return username.strip().lower()


def validate_username(username: str) -> tuple[bool, str]:
    """Sprawdza poprawność nazwy użytkownika.

    Zwraca (True, "") dla poprawnej nazwy albo (False, komunikat błędu).
    """
    if not isinstance(username, str):
        return False, "Nazwa użytkownika musi być tekstem."
    name = normalize_username(username)
    if not name:
        return False, "Nazwa użytkownika nie może być pusta."
    if len(name) < MIN_USERNAME_LENGTH:
        return False, f"Nazwa użytkownika musi mieć co najmniej {MIN_USERNAME_LENGTH} znaki."
    if len(name) > MAX_USERNAME_LENGTH:
        return False, f"Nazwa użytkownika może mieć najwyżej {MAX_USERNAME_LENGTH} znaków."
    if not all(char.isalnum() or char in ALLOWED_SPECIAL_CHARS for char in name):
        return False, "Nazwa może zawierać tylko litery, cyfry oraz znaki '_' i '-'."
    return True, ""


def find_username(data: dict, username: str) -> str | None:
    """Zwraca klucz istniejącego użytkownika (bez względu na wielkość liter) albo None."""
    if not isinstance(username, str):
        return None
    wanted = normalize_username(username)
    for existing in _get_users(data):
        if existing.strip().lower() == wanted:
            return existing
    return None


def user_exists(data: dict, username: str) -> bool:
    """Sprawdza, czy użytkownik o podanej nazwie istnieje."""
    return find_username(data, username) is not None


def list_users(data: dict) -> list[str]:
    """Zwraca alfabetyczną listę nazw wszystkich użytkowników."""
    return sorted(_get_users(data), key=str.lower)


def create_user(data: dict, username: str) -> tuple[bool, str]:
    """Tworzy nowego użytkownika z pustymi listami kategorii i przypomnień.

    Zwraca (True, nazwa zapisana w danych) albo (False, komunikat błędu).
    """
    if not isinstance(data, dict):
        return False, "Nieprawidłowe dane – oczekiwano słownika."
    is_valid, error = validate_username(username)
    if not is_valid:
        return False, error
    name = normalize_username(username)
    if user_exists(data, name):
        return False, f"Użytkownik '{name}' już istnieje."
    ensure_data_structure(data)
    data["users"][name] = empty_user_data()
    return True, name

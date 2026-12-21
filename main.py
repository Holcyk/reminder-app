from cli import show_manual, prompt_int

def show_main_menu():
    menu = """
   ==================================================
                    MENU GŁÓWNE 
   ==================================================
   
   1 - PRZYPOMNIENIA
   
   2 - KATEGORIE
   
   3 - UŻYTKOWNICY
   
   4 - POMOC
   
   0 - WYJŚCIE Z PROGRAMU
   
   ==================================================
   """
    print(menu)

def main() -> None:
    while True:
        show_main_menu()
        choice = prompt_int("Co chcesz zrobić?\n")
        if choice == 1:
            print("[DO ZROBIENIA] Menu przypomnień (dodawanie, edycja, usuwanie, filtrowanie)")

        elif choice == 2:
            print("[DO ZROBIENIA] Menu kategorii (dodawanie, usuwanie, wyświetlanie kategorii)")

        elif choice == 3:
            print("[DO ZROBIENIA] Zarządzanie użytkownikami (dodawanie użytkowników lub przełączenie użytkownika)")

        elif choice == 4:
            show_manual()
        elif choice == 0:
            print("Do zobaczenia!")
            return
        else:
            print("Musisz wybrać jedną z opcji spośród menu, spróbuj jeszcze raz lub odwiedź zakładkę pomoc: ")

if __name__ == "__main__":
    main()

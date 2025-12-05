
class Manager:
    def __init__(self, menu: "Menu", submanager: "SubManager"):
        self.menu = menu
        self.submanager = submanager

    def start(self):
        while True:
            self.menu.show()
            choice = self.menu.get_choice()
            if choice == "Wyjdź":
                break
            else:
                self.execute(choice)

    def execute(self, choice):
        if choice == "Dodaj notatkę":
            note = input("Wpisz notatkę: ")
            self.submanager.add_note(note)

        elif choice == "Dodaj wizytówkę (Card)":
            card = input("Wpisz wizytówkę: ")
            self.submanager.add_card(card)

        elif choice == "Wyświetl wszystkie notatki":
            self.submanager.show_notes()

        elif choice == "Wyświetl wszystkie wizytówki":
            self.submanager.show_cards()
            
        else:
            print("Nieprawidłowy wybór.")

class Menu:
    def __init__(self):
        self.menu = ["Dodaj notatkę", "Dodaj wizytówkę (Card)", "Wyświetl wszystkie notatki", "Wyświetl wszystkie wizytówki", "Wyjdź"]

    def show(self):
        print("Menu: \n")
        for item in self.menu:
            print(item)    
        
    def get_choice(self):

        self.user_choice = input("Dokonaj wyboru z menu.")
        
        return self.user_choice
                                                        
class SubManager:
    def __init__(self):
        self.notes = []
        self.cards = []

    def add_note(self, note: str):
        self.notes.append(note)
        print("Notatka dodana.")
    
    def add_card(self, card: str):
        self.cards.append(card)
        print("Wizytówka dodana.")
    
    def show_notes(self):
        if not self.notes:
            print("Brak notatek.")
        else:
            print("Notatki:")
            for note in self.notes:
                print("-", note)

    def show_cards(self):
        if not self.cards:
            print("Brak wizytówek.")
        else:
            print("Wizytówki:")
            for card in self.cards:
                print("-", card)

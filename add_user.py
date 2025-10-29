from models import User



def main():
    print("Ajout d'un nouvel utilisateur")
    email = input("Email: ").strip()
    first_name = input("Prénom: ").strip()
    last_name = input("Nom: ").strip()
    password = input("Mot de passe : ")
    role = input("Rôle (customer/admin) [customer] : ").strip() or "customer"

    try: 
        user = User(email, first_name, last_name,password, role)
        user.save()
        print("Utilisateur ajouté !")
    except Exception as e:
        print("Erreur:", str(e))


if __name__ == "__main__":
    main()
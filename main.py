import json


def load_students():
    try:
        with open("students.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


def menu():
    print("\n=========== STUDENT MANAGER ===========")
    print("1) Ajouter un étudiant")
    print("2) Afficher les étudiants")
    print("3) Quitter")
    print("4) Supprimer un étudiant")
    print("5) Rechercher un étudiant")
    print("6) Modifier un étudiant")


students = load_students()


while True:

    menu()

    choix = input("Entrer votre choix: ")


    if choix == "1":

        name = input("Entrer le nom de l'étudiant: ")

        while True:
            try:
                age = int(input("Entrer l'âge: "))
                break

            except ValueError:
                print("Entrer un nombre valide")


        if len(students) == 0:
            new_id = 1

        else:
            new_id = max(student["id"] for student in students) + 1


        student = {
            "id": new_id,
            "name": name,
            "age": age
        }


        students.append(student)

        save_students(students)

        print("Étudiant ajouté avec succès.")


    elif choix == "2":

        if len(students) == 0:
            print("Aucun étudiant trouvé.")

        else:

            print("\n=========== LISTE DES ETUDIANTS ===========")

            for student in students:
                print("ID:", student["id"])
                print("Nom:", student["name"])
                print("Age:", student["age"])
                print("-------------------------------------------")


    elif choix == "3":

        print("Quitter...")
        break


    elif choix == "4":

        try:
            student_id = int(input("Entrer l'ID de l'étudiant à supprimer: "))

        except ValueError:
            print("ID invalide.")
            continue


        found = False


        for student in students:

            if student["id"] == student_id:

                students.remove(student)

                save_students(students)

                print("Étudiant supprimé avec succès.")

                found = True

                break


        if found == False:
            print("Étudiant non trouvé.")


    elif choix == "5":

        try:
            student_id = int(input("Entrer l'ID de l'étudiant à rechercher: "))

        except ValueError:
            print("ID invalide.")
            continue


        found = False


        for student in students:

            if student["id"] == student_id:

                print("\nÉtudiant trouvé:")

                print("ID:", student["id"])
                print("Nom:", student["name"])
                print("Age:", student["age"])

                found = True

                break


        if found == False:
            print("Étudiant non trouvé.")


    elif choix == "6":

        try:
            student_id = int(input("Entrer l'ID de l'étudiant à modifier: "))

        except ValueError:
            print("ID invalide.")
            continue


        found = False


        for student in students:

            if student["id"] == student_id:

                print("Nom actuel:", student["name"])
                print("Age actuel:", student["age"])

                new_name = input("Entrer le nouveau nom: ")


                while True:
                    try:
                        new_age = int(input("Entrer le nouvel âge: "))
                        break

                    except ValueError:
                        print("Entrer un âge valide.")


                student["name"] = new_name
                student["age"] = new_age

                save_students(students)

                print("Étudiant modifié avec succès.")

                found = True

                break


        if found == False:
            print("Étudiant non trouvé.")


    else:
        print("Erreur: choix invalide.")

# Voting System using Functions

tvk = 0
dmk = 0
admk = 0
bjp = 0
congress = 0
ntk = 0
nota = 0

def cast_vote():
    global tvk, dmk, admk, bjp, congress, ntk, nota

    print("\n===== PARTY LIST =====")
    print("1. TVK")
    print("2. DMK")
    print("3. ADMK")
    print("4. BJP")
    print("5. CONGRESS")
    print("6. NTK")
    print("7. NOTA")

    choice = input("Enter your vote (1-7): ")

    if choice == "1":
        tvk += 1
        print("Vote cast for TVK")
    elif choice == "2":
        dmk += 1
        print("Vote cast for DMK")
    elif choice == "3":
        admk += 1
        print("Vote cast for ADMK")
    elif choice == "4":
        bjp += 1
        print("Vote cast for BJP")
    elif choice == "5":
        congress += 1
        print("Vote cast for CONGRESS")
    elif choice == "6":
        ntk += 1
        print("Vote cast for NTK")
    elif choice == "7":
        nota += 1
        print("Vote cast for NOTA")
    else:
        print("Invalid Vote")

def show_result():
    print("\n===== VOTING RESULTS =====")
    print("TVK      :", tvk)
    print("DMK      :", dmk)
    print("ADMK     :", admk)
    print("BJP      :", bjp)
    print("CONGRESS :", congress)
    print("NTK      :", ntk)
    print("NOTA     :", nota)

def main():
    while True:
        print("\n===== ONLINE VOTING SYSTEM =====")
        print("1. Cast Vote")
        print("2. Show Results")
        print("3. Exit")

        option = input("Enter option: ")

        if option == "1":
            cast_vote()
        elif option == "2":
            show_result()
        elif option == "3":
            print("Voting Closed")
            break
        else:
            print("Invalid Option")

main()
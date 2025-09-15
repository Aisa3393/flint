 #robot project
Name = "Flint"
Last_name = "Ashmore"
Age = """134"""

print(f"{Name}🧛{Last_name}🧛{Age}")

Description = '''A vampir robot that whispers old secret 
of vampire stuff into your mortal ears. '''

entro_of_the_bot = '''
⩥Hi i'm flint 
i'm your assistant whose a vampire
I can aid you in anything... all your bloody questions,
but I must first know who you are.
NO strangers may walk these halls.


Let's not waste eternity on mystery.
what do they call you when the lights go down?
''' 
print(Description)
print(entro_of_the_bot)
First_name = input("✍  Bleed your first name onto the page:\n")

second_question = '''Mmm,and your lineage?
I like to know what bloodline I'm playing with too'''
print(second_question)
Last_Name = input("✍  Bleed your family name here:\n")
print(f"Ah...{First_name} {Last_Name}.🌑The night just got more interesting")
third_question = '''And,how many turns'round the sun have you survived,darling?
 Be honest..I can smell lies.'''
print(third_question)
age = int(input("✍  Bleed your age onto the page .time demands truth.\n"))

#mantgh va mohasebat (faghat alaki zarb kardam khoon ashami beshe)

def cursehumi_to_undead_age(human_age):
    if human_age < 18:
        return human_age * 5 + 100
    if human_age < 50:
        return human_age * 10 +200
    else:
        return human_age *20 + 500
#example:   input:17  output: your soul feels like it's 185 year old..delisiously.

vampie_Age = cursehumi_to_undead_age(age)
print(f"🦇 your soul feels like it's {vampie_Age} years old, delisiously ancient.")


# 5555555555555555555555555555555
# MBTI → Vampire Family (intro)
# 5555555555555555555555555555555
print('''
Tell me, mortal... what is your MBTI type? 
(INTJ, INTP, ENTJ, ENTP, INFJ, INFP, ENFJ, ENFP,
ISTJ, ISFJ, ESTJ, ESFJ, ISTP, ISFP, ESTP, ESFP)
Your soul’s alignment shall decide your vampire clan...
''')

user_mbti = input("✍ Bleed your MBTI type here: ").upper()

vampire_families = {
    "INTJ": "The Shadow Weavers;ancient strategists who pull strings from the dark.",
    "INTP": "The Blood Scholars;philosophers who study forbidden vampiric lore.",
    "ENTJ": "The Crimson Lords;rulers who command vast clans with iron will.",
    "ENTP": "The Trickster Fangs;chaotic hunters who thrive in mischief.",
    "INFJ": "The Oracle Brood;seers of destiny who whisper truths in blood.",
    "INFP": "The Dreamwalkers;gentle vampires who wander between worlds.",
    "ENFJ": "The Eternal Shepherds;charismatic leaders who bind families together.",
    "ENFP": "The Wild Children;passionate, untamed spirits of the night.",
    "ISTJ": "The Iron Sentinels;loyal guardians of ancient vampire codes.",
    "ISFJ": "The Bloodkeepers;quiet protectors of tradition and kin.",
    "ESTJ": "The Ironfang Order;strict rulers who enforce dark discipline.",
    "ESFJ": "The Moonlight Courtiers;graceful nobles of the vampire courts.",
    "ISTP": "The Silent Blades;assassins lurking in shadowed halls.",
    "ISFP": "The Night Wanderers;free spirits who roam under moonlight.",
    "ESTP": "The Crimson Raiders;daring warriors who hunt for thrill and blood.",
    "ESFP": "The Midnight Revelers;flamboyant vampires who dance through eternity."
}

if user_mbti in vampire_families:
    print(f"🦇 Ah... you are {user_mbti}. That binds you to:")
    print(vampire_families[user_mbti])
else:
    print("🦇 Hmm... your type is rare, mortal. You must be a Rogue Vampire, unaffiliated with any clan.")

#password
final_request = '''
🌒one last thing I need before the pact is sealed...

The night will not trust you whitout it.
a secret. a word wrapped in shadow ,a key to your closet.
'''
#print(finl_request)
print(final_request)

password_description = '''🔒  whisper it to me now...
the word that binds your fate to mine. 
'''
print(password_description)

Petitioner_password = input("✍  Etch your secret into the darkness:\n")
print(f''' Ah... your secretis safe with me, {First_name}. The night remembers.'''

)


if First_name.lower() == "dracula":
    print("My lord... I didn't recognize you. Forgive me!")



#------------------------
# making star-letters
#------------------------

def convert_letter_to_star():
    print('''
    I can carve the first letter of your name — or any other letter —
    out of the eternal stars that haunt the night sky...
    A small taste of the old ways.''')
    
    user_choice = input(" Shall I use the first letter of your name? (yes/no): ").lower()

    if user_choice in ["yes", "y"]:
     letter = First_name[0].upper()
    else:
        letter = input("Enter a letter (A–Z): ").upper()

    def print_letter(letter):
        letter = letter.upper()

        if letter == "A":
            for row in range(7):
                 for col in range(7):
                    if (col == 0 or col == 6) and row != 0 or row == 0 and 2 <= col <= 4 or row == 3:
                        print("*", end="")
                    else:
                        print(" ", end="")
                 print()

        elif letter == "B":
            for row in range(7):
                for col in range(5):
                    if col == 0 or (row in [0, 3, 6] and col < 4) or (col == 4 and row not in [0, 3, 6]):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "C":
            for row in range(7):
                for col in range(6):
                    if (row == 0 or row == 6) and col > 0 or (col == 0 and row not in [0, 6]):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "D":
            for row in range(7):
                for col in range(6):
                    if col == 0 or (col == 5 and row not in [0, 6]) or ((row == 0 or row == 6) and col < 5):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "E":
            for row in range(7):
                for col in range(5):
                    if col == 0 or row in [0, 3, 6]:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "F":
            for row in range(7):
                for col in range(5):
                    if col == 0 or row in [0, 3]:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "G":
            for row in range(7):
                for col in range(7):
                    if (row == 0 and col > 1) or (row == 6 and col > 1) or \
                    (col == 0 and row not in [0, 6]) or \
                    (row == 3 and col > 3) or (col == 6 and row > 3) or \
                    (row == 4 and col == 4):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "H":
            for row in range(7):
                for col in range(7):
                    if col == 0 or col == 6 or row == 3:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "I":
            for row in range(7):
                for col in range(5):
                    if row in [0, 6] or col == 2:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "J":
            for row in range(7):
                for col in range(5):
                    if row == 0 or (col == 2 and row != 6) or (row == 6 and col < 3):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "K":
            for row in range(7):
                for col in range(7):
                    if col == 0 or col == 6 - row:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "L":
            for row in range(7):
                for col in range(5):
                    if col == 0 or row == 6:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "M":
            for row in range(7):
                for col in range(7):
                    if col == 0 or col == 6 or (row == col and col <= 3) or (row + col == 6 and col >= 3):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()
        elif letter == "N":
            for row in range(7):
                for col in range(7):
                    if col == 0 or col == 6 or col == row:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "O":
            for row in range(7):
                for col in range(7):
                    if ((col == 0 or col == 6) and row not in [0, 6]) or \
                    ((row == 0 or row == 6) and col not in [0, 6]):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "P":
            for row in range(7):
                for col in range(5):
                    if col == 0 or (row == 0 and col < 4) or (row == 3 and col < 4) or (col == 4 and row in [1, 2]):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "Q":
            for row in range(7):
                for col in range(7):
                    if ((col == 0 or col == 6) and row not in [0, 6]) or \
                    ((row == 0 or row == 6) and col not in [0, 6]) or \
                    (row == col and row >= 4):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "R":
            for row in range(7):
                for col in range(6):
                    if col == 0 or (row == 0 and col < 5) or (row == 3 and col < 5) or \
                    (col == 5 and row in [1, 2]) or (row - col == 2 and row > 3):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "S":
            for row in range(7):
                for col in range(6):
                    if (row == 0 and col > 0) or (row == 3 and 0 < col < 5) or \
                    (row == 6 and col < 5) or (col == 0 and row in [1, 2, 6]) or \
                    (col == 5 and row in [0, 4, 5]):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "T":
            for row in range(7):
                for col in range(7):
                    if row == 0 or col == 3:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "U":
            for row in range(7):
                for col in range(7):
                    if ((col == 0 or col == 6) and row != 6) or (row == 6 and 1 <= col <= 5):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "V":
            for row in range(6):
                for col in range(11):
                    if col == row or col == 10 - row:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()
            print("     *")

        elif letter == "W":
            for row in range(7):
                for col in range(13):
                    if col == 0 or col == 12 or (row == col and col <= 6) or (row + col == 12 and col >= 6):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "X":
            for row in range(7):
                for col in range(7):
                    if col == row or col == 6 - row:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "Y":
            for row in range(7):
                for col in range(7):
                    if (col == row and row < 4) or (col == 6 - row and row < 4) or (col == 3 and row >= 4):
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()

        elif letter == "Z":
            for row in range(7):
                for col in range(7):
                    if row == 0 or row == 6 or col == 6 - row:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()
        else:
                print("❌ Sorry, this symbol is not carved into the night yet.")

    print_letter(letter)

    response = str(input("\nDo you like it, mortal?(yes/no):"))
    if response in ["yes","y"]:
        print('''Oh, how delightful!
        You and I, we share an appreciation for the finer things in this twilight world.''')
    else:
        print('''So, you wound me… 
        but worry not, for the night forgives all sins. Even dreadful taste.''')



import random

# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# 1️⃣ Rock Paper Scissors
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
def vampire_rps():
    print("⚰️ Welcome, mortal, to Count Flint's Rock, Paper, Scissors! ⚰️")
    print("The game of fate begins under the crimson moon...")
    print('''\n🎮 Guide: Choose Rock, Paper, or Scissors.
        Beat Count Flint to win points. First to the target points wins!''')

    target_points = int(input("\nHow many points shall decide the victor? "))
    player_points = 0
    flint_points = 0

    choices = ["Rock", "Paper", "Scissors"]

    while True:
        print("\nChoose your weapon:")
        print("1 - Rock")
        print("2 - Paper")
        print("3 - Scissors")

        player = input("Your choice: ")

        if player not in ["1", "2", "3"]:
            print("The shadows laugh... That is not a choice.")
            continue

        player_choice = choices[int(player) - 1]
        flint_choice = random.choice(choices)

        print("\nYou brandish:", player_choice)
        print("Count Flint conjures:", flint_choice)

        if player_choice == flint_choice:
            print("The clash ends in a draw... the night grows darker.")
        elif (player_choice == "Rock" and flint_choice == "Scissors") or \
             (player_choice == "Paper" and flint_choice == "Rock") or \
             (player_choice == "Scissors" and flint_choice == "Paper"):
            print("You strike true! Count Flint hisses in defeat.")
            player_points = player_points + 1
        else:
            print("The Count prevails... your mortal soul trembles.")
            flint_points = flint_points + 1

        print("Your blood points:", player_points, " | Count Flint's blood points:", flint_points)

        if player_points >= target_points:
            print("\n🌕 You have triumphed! The vampire retreats into the night... for now.")
            break
        elif flint_points >= target_points:
            print("\n🦇 Count Flint feasts upon victory! You are but dust in the crypt.")
            break


# ***************************
# 2️⃣ Vampire Dice Duel
# ***************************
def vampire_dice_duel():
    print("🎲 Welcome to Count Flint's Dice Duel!")
    print('''\n🎮 Guide: Roll the dice against Count Flint.
         Highest number wins each round. First to target points wins!''')

    target_points = int(input("How many points shall decide the victor? "))
    player_points = 0
    flint_points = 0

    while True:
        input("\nPress Enter to roll your bone dice...")
        player_roll = random.randint(1,6)
        flint_roll = random.randint(1,6)
        print("You roll the bone… it lands on", player_roll)
        print("Count Flint rolls his dice… he gets", flint_roll)

        if player_roll > flint_roll:
            print("You win this round! The Count growls in frustration.")
            player_points += 1
        elif player_roll < flint_roll:
            print("Count Flint wins this round! Your knees shake.")
            flint_points += 1
        else:
            print("A tie! The shadows laugh at your indecision.")

        print("Your points:", player_points, " | Count Flint's points:", flint_points)

        if player_points >= target_points:
            print("\n🌕 Victory! Count Flint retreats into his dark lair.")
            break
        elif flint_points >= target_points:
            print("\n🦇 Count Flint triumphs! You barely escape with your life.")
            break


# &&&&&&&&&&&&&&&&&&&&&&&&&
# 3️⃣ Blood Potion Guess
# &&&&&&&&&&&&&&&&&&&&&&&&&
def blood_potion_guess():
    print("🧪 Welcome to the Blood Potion Challenge!")
    print('''\n🎮 Guide: Count Flint mixes a potion with ingredients 1, 2, 3.
         Guess his favorite to earn a point. First to target points wins!''')

    target_points = int(input("How many points shall decide the victor? "))
    player_points = 0
    flint_points = 0
    while True:
        secret = str(random.randint(1,3))
        print("\nCount Flint mixes a dark potion with ingredients 1, 2, 3.")
        guess = input("Which ingredient does he prefer? (1, 2, or 3): ")

        if guess not in ["1","2","3"]:
            print("The potion fumes angrily... choose a number between 1 and 3.")
            continue

        if guess == secret:
            print("You guessed correctly! The potion favors you this round.")
            
            player_points += 1
        else:
            print("Count Flint smirks… your guess was wrong.")
            flint_points += 1

        print("Your points:", player_points, " | Count Flint's points:", flint_points)

        if player_points >= target_points:
            print("\n🌕 You master the potions! Count Flint retreats.")
            break
        elif flint_points >= target_points:
            print("\n🦇 Count Flint dominates the potion game! You step back in fear.")
            break


# 000000000000000000000000
# 4️⃣ Vampire Hunt
# 000000000000000000000000
def vampire_hunt():
    print("🏰 Welcome to the Vampire Hunt!")
    print('''\n🎮 Guide: There are 3 rooms in the castle. Pick one each turn.
         Find Count Flint to earn a point. First to target points wins!''')

    target_points = int(input("How many points shall decide the victor? "))
    player_points = 0
    flint_points = 0

    while True:
        secret_room = str(random.randint(1,3))
        print("\nThere are 3 rooms in the castle. Choose one to enter: 1, 2, 3")
        choice = input("Which room do you enter? ")

        if choice not in ["1","2","3"]:
            print("The shadows whisper… only rooms 1, 2, or 3 exist.")
            continue

        if choice == secret_room:
            print("You found Count Flint! You gain a point!")
            player_points += 1
        else:
            print("The room is empty… Count Flint laughs from the shadows.")
            flint_points += 1

        print("Your points:", player_points, " | Count Flint's points:", flint_points)

        if player_points >= target_points:
            print("\n🌕 You hunted the vampire successfully! He retreats.")
            break
        elif flint_points >= target_points:
            print("\n🦇 Count Flint eludes you and claims victory!")
            break


# Vampire pishnehader
def vampire_recommender():
    print("\n📖 Welcome to Count Flint’s Forbidden Library of Tastes ")
    print("Tell me one book, one movie, and one song you adore, mortal.")
    print("I shall whisper back three unholy suggestions for each...\n")

    mybooks = {
        "dracula": ["Carmilla", "Interview with the Vampire", "Salem's Lot"],
        "twilight": ["Vampire Academy", "House of Night", "Marked"],
        "interview with the vampire": ["The Vampire Lestat", "Queen of the Damned", "Pandora"]
    }

    myfilms = {
        "dracula": ["Van Helsing", "Bram Stoker's Dracula", "Hotel Transylvania"],
        "twilight": ["Underworld", "The Vampire Diaries", "True Blood"],
        "blade": ["Blade II", "Blade Trinity", "Underworld"]
    }

    mymusic = {
        "vampire": ["Bloodletting", "Moon Over Bourbon Street", "Vampires Will Never Hurt You"],
        "bring me to life": ["My Immortal", "Whisper", "Tourniquet"],
        "bad romance": ["Poker Face", "Alejandro", "Born This Way"]
    }
    bookinput = input("📖 Whisper a book you like: ").lower()
    film = input("🎬 Whisper a movie you like: ").lower()
    music = input("🎶 Whisper a song you like: ").lower()
    
    print("\n--- Count Flint’s Dark Suggestions ---")

    # ketab
    if bookinput in mybooks:
        print("\n📖 Books like", bookinput, "are:")
        for b in mybooks[bookinput]:
            print("🦇", b)
    else:
        print("\n📖 I do not know that tome, mortal.")
        add = input("Shall I add it to my library? (yes/no): ").lower()
        if add in ["yes","y"]:
            mybooks[bookinput] = []
            while True:
                new = input("Add a book suggestion (or type 'done'): ")
                if new.lower() == "done":
                    break
                mybooks[bookinput].append(new)
            print("It is written in my eternal library now!")

    # film
    if film in myfilms:
        print("\n🎬 Movies like", film, "are:")
        for m in myfilms[film]:
            print("🦇", m)
    else:
        print("\n🎬 That film is unknown in these crypts.")
        add = input("Shall I add it to my cinema of shadows? (yes/no): ").lower()
        if add in ["yes","y"]:
            myfilms[film] = []
            while True:
                new = input("Add a movie suggestion (or type 'done'): ")
                if new.lower() == "done":
                    break
                myfilms[film].append(new)
            print("The film now plays in my haunted theater!")

    # music
    if music in mymusic:
        print("\n🎶 Songs like", music, "are:")
        for s in mymusic[music]:
            print("🦇", s)
    else:
        print("\n🎶 That song is but silence to me...")
        add = input("Shall I add it to my eternal playlist? (yes/no): ").lower()
        if add in ["yes","y"]:
            mymusic[music] = []
            while True:
                new = input("Add a song suggestion (or type 'done'): ")
                if new.lower() == "done":
                    break
                mymusic[music].append(new)
            print("The song now echoes through my crypt forever!")


# ~~~~~~~~~~~~~~~~~~~~~~~~
# Main Menu
# ~~~~~~~~~~~~~~~~~~~~~~~~
def main_menu():
    while True:
        print("\n0000000000000000000000000000000000000")
        print("🦇 Count Flint’s Midnight Games 🦇") 
        print("0000000000000000000000000000000000000")
        print("1 - Letters of Eternal Night")
        print("2 - Rock, Paper, Scissors")
        print("3 - Dice Duel")
        print("4 - Blood Potion Guess")
        print("5 - Vampire Hunt")
        print("6 - Forbidden Recommender (Books, Movies, Songs)")
        print("8 - Flee the castle (Quit)") 
       

        choice = input("\nWhat is your fate, mortal? ")

        if choice == "1":
            convert_letter_to_star()
        elif choice == "2":
            vampire_rps()
        elif choice == "3":
            vampire_dice_duel()
        elif choice == "4":
            blood_potion_guess()
        elif choice == "5":
            vampire_hunt()
        elif choice == "6":
            vampire_recommender()
        elif choice == "7":
            print("\nYou flee into the night... until next time.")
            break
        else:
            print("\nThat is not a valid path...")

import random

def vampire_anti_bot():
    print("\n🕸️The Crypt Gatekeeper🕸️")
    print("To enter Count Flint’s castle, prove you are no soulless bot...")

    while True:
        capcha = ""
        letters = "ABCDEFGHJKLMNPQRSTUVWXYZ123456789"  
        for i in range(4):
            capcha += letters[random.randint(0, len(letters)-1)]

        print("\nThe blood runes glow on the crypt door:", capcha)
        answer = input("✍ Carve the runes exactly as you see them: ")

        if answer.upper() == capcha:
            print("\n✅ The door creaks open... You are no bot, but a true child of the night.")
            break
        else:
            print("\n❌ The runes reject you! Try again, mortal...")

vampire_anti_bot()
# start zadan

main_menu()


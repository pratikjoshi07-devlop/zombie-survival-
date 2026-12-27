health =100
supplies=0
import random
print("🧟 ZOMBIE SURVIVAL - Indore")
print("Raat ke 11 baje hain. Hostel ke bahar ajeeb awaazein aa rahi hain...")
print()
print("1. Darwaza khol ke dekho")
print("2. Chhat pe bhaago")
print("3. Dost ko phone karo")

choice = input("Kya karoge? (1/2/3): ")

if choice == "1":
    print("Darwaze ke bahar zombie khada tha! GAME OVER 💀")
elif choice == "2":
    print("Chhat pe pahunch gaye. Abhi ke liye safe ho... 🏃")
    print("Chhat se dikha - poori gali mein zombie hain!")
    print("1. Paani ki tanki ke peeche chhupo")
    print("2. Dusri chhat pe koodo")
    choice2 = input("Kya karoge? (1/2): ")
    if choice2 == "1":
        print("Chhup gaye. Subah tak wait karna padega...")
      
    elif choice2 == "2":
        health = health - 20
        print("Kood gaye, lekin pair mein chot lagi! Health:", health)
        print()
        print("Subah ho gayi. Neeche kirana dukaan khuli dikh rahi hai.")
        print("1. Dukaan se khana looto")
        print("2. Bina khaye aage badho")
        choice3 = input("Kya karoge? (1/2): ")
        if choice3 == "1":
            supplies = supplies + 3
            if random.choice([True, False]):
                health = health - 30
                print("Zombie ne hamla kiya! Lad ke nikle, khana mil gaya.")
            else:
                print("Koi zombie nahi tha. Khana mil gaya!")
        elif choice3 == "2":
            health = health - 10
            print("Bhookh se kamzori aa gayi.")
        print("Health:", health, "| Supplies:", supplies)
        print()
    print("Dukaan ke bahar ek Royal Enfield khadi hai, chaabi lagi hui!")
    print("1. Bike leke sheher se bhaago")
    print("2. Paidol jungle ki taraf jao")
    choice4 = input("Kya karoge? (1/2): ")
    if choice4 == "1":
        if random.choice([True, False]):
            print("Bike start ho gayi! Zombie peeche reh gaye!")
            health = health + 10
        else:
            print("Petrol khatm tha! Dhakka marna pada.")
            health = health - 20
    elif choice4 == "2":
        health = health - 15
        print("Jungle mein raat bhar bhatke...")
    print()
    if health <= 0:
        print("💀 GAME OVER - Tum zombie ban gaye.")
    elif supplies >= 3:
        print("🏆 TUM BACH GAYE! Khana bhi hai, jaan bhi.")
    else:
        print("😰 Bach toh gaye, lekin bhookhe ho...")
    print("Final Health:", health, "| Supplies:", supplies)
elif choice == "3":
    print("Dost bola - bhai, main bhi phas gaya hun!")
else:
    print("Galat choice! Zombie aa gaya!")
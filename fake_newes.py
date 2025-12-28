# import the random
import random

#create subjects
subjects = ["shahrukh khan",
            "virat kholi",
            "nirmala sithraman",
            "a mumbai cat",
            "a group of monkey"]

#create actions 
actions = ["launches",
           "cancels"
           "dance with",
           "eats",
           "declears war on",
           "orders",
           "celebrates"]

#create places
indian_places = [
    "at red fort",
    "in mumbai local train",
    "a plate of samosa",
    "inside parliament",
    "at ganga ghat",
    "during ipl match",
    "at india gate"
]
# start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    indian_place= random.choice(indian_places)


    headline =f"BREAKING NEWS: {subject} {action} {indian_place}"
    print("\n"+ headline)
    

    user_input = input("\nDo you want another headline?(yes/no)").strip().lower()
    if user_input == "no":
        break
#   print goodbye message
print("\n Thanks fro using the fake news headline generator . have a fun day") 
   
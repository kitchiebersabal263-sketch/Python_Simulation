# Python Simulation 11
# Python List

#working with list
girl_friends = ["Jena", "Roshel", "Jelyn", "Cami"]
boy_friends = ["Ivan", "Sachin", "Lowi", "Kebenay", "Gemawers", "Niknik"]
interests = ["volleyball", "volleyball", "volleyball", "volleyball", "volleyball", "volleyball", "volleyball", "volleyball", "volleyball", "volleyball"]
girl_friend_details = ["Jena": ["talkative", "friendly", "smart"],"Roshel": ["social", "conyo"],"Cami": ["genius", "nonchalant", "lowkey"],"Jelyn": ["smiling", "demure", "simple"]]

#indexing a list
print(girl_friends[0])  
print(boy_friends[3])   
print(interests[1])

#list within a list
all_friends = [girl_friends, boy_friends]
first_girl = all_friends[0][0]
second_boy = all_friends[1][1]
last_girl = all_friends[0][-1]
third_boy = all_friends[1][2] 
print(all_friends)
print(f"First girl friend: {first_girl}")
print(f"Second boy friend: {second_boy}")
print(f"Last girl friend: {last_girl}")
print(f"Third boy friend: {third_boy}")


#class list
total_girl_friends = len(girl_friends)
print(f"Total girl friends: {total_girl_friends}")

#iterate a list
for friend in girl_friends:
    print(f"Girl friend: {friend}")
for friend in boy_friends:
    print(f"Boy friend: {friend}")

#update a list
girl_friends[1] = "Roselle"
print(girl_friends)
boy_friends[0:2] = ["Gilbert", "Josip"]
print(boy_friends)

#removing, deleting, and popping item in the list
girl_friends.remove("Jena")
print(girl_friends)
last_boy = boy_friends.pop()
print(f"Last boy popped: {last_boy}")
print(boy_friends)
del girl_friends[2]
print(girl_friends)

#exploring some more list methods
girl_friends.append("JENALYN")  
boy_friends.append("Gelo") 
print(girl_friends)
print(boy_friends)

#reversing a list
print("\nReversing list example:")
girl_friends.reverse()  # Reverse girl friends list
boy_friends.reverse()   # Reverse boy friends list
print(girl_friends)
print(boy_friends)

# 9. Accessing a sliced list (Slicing the list)
print("\nSlicing list example:")
first_two_girls = girl_friends[:2]  # Access first two girl friends
first_two_boys = boy_friends[:2]    # Access first two boy friends
print(first_two_girls)
print(first_two_boys)

# 10. Extending a list
print("\nExtending list example:")
new_girls = ["Ella", "Leah"]
girl_friends.extend(new_girls)  # Extend girl friends with new friends
print(girl_friends)

# 11. Counting occurrences in a list
print("\nCounting values in a list example:")
ivan_count = boy_friends.count("Ivan")  # Count how many times "Ivan" appears
print(f"Ivan count: {ivan_count}")

# 12. Copying a list
print("\nCopying list example:")
girl_friends_copy = girl_friends.copy()  # Copying the girl friends list
print(girl_friends_copy)

# 13. Sorting a list (Sorting by ASCII decimal)
print("\nSorting list example:")
girl_friends.sort()  # Sorting girl friends alphabetically
boy_friends.sort()   # Sorting boy friends alphabetically
print(girl_friends)
print(boy_friends)

# More examples with other string methods and conditions
print("\nString methods and conditions examples:")

# Example of string join
all_friends_string = ", ".join(girl_friends + boy_friends)
print(f"All friends: {all_friends_string}")

# String capitalization example
qualities = ["smart", "talkative", "friendly"]
capitalized_qualities = [q.capitalize() for q in qualities]
print(f"Capitalized qualities: {capitalized_qualities}")

# Conditional examples with if, elif, else
for friend in girl_friends:
    if friend == "Roselle":
        print(f"{friend} is social and conyo.")
    elif friend == "Cami":
        print(f"{friend} is genius and lowkey.")
    else:
        print(f"{friend} has other qualities.")

# Example of while loop
i = 0
while i < len(boy_friends):
    print(f"Boy friend {i + 1}: {boy_friends[i]}")
    i += 1

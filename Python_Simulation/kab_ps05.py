#PROBLEM SET [05]
#The "My Favorites" Application

from datetime import datetime

print()
print('\t\t\t "MY FAVORITES"\n\n ')
print("Please enter your top five favorite objects.")
print()
favoriteO1 = input("Favorite object 1: ")
favoriteO2 = input("Favorite object 2: ")
favoriteO3 = input("Favorite object 3: ")
favoriteO4 = input("Favorite object 4: ")
favoriteO5 = input("Favorite object 5: ")
FavoriteObjects = favoriteO1 + favoriteO2 + favoriteO3 + favoriteO4 + favoriteO5, sep = "\t\t", end = "\n\n"

print("\nPlease enter at least three hobbies or interests.\n\n")
hobby_1 = input("Hobby or interest 1: ")
hobby_2 = input("Hobby or interest 2: ")
hobby_3 = input("Hobby or interest 3: ")
Hobbies = hobby_1 + hobby_2 + hobby_3, sep = "\t\t", end = "\n\n"

print("\t\t Enter the date and time when you enjoyed each of your favorite objects, hobbies or interest using this format(YYYY-MM-BB HH:MM):")
dateobj = input(f" Best memories with {Favorite_Objects} (YYYY-MM-DD HH:MM): ")
time = input(f" When do you enjoy {Hobbies} (HH:MM): ")
date= datetime.strptime(dateobj,"%Y-%m-%d %H:%M")
time= datetime.strptime(time ,"%Y-%m-%d %H:%M")


Narrative = f"""My top five favorite objects are {favoriteO1}, {favoriteO2}, {favoriteO3}, {favoriteO4}, and {favoriteO5}. 
I have a best memories with my {Favorite_Objects} on {date}.
Each of these is special for me because of its unique qualities and the memories associated with it. 
In addition to these favorites, I enjoy pursuing my hobbies, which include {hobby_1}, {hobby_2}, and {hobby_3} everyday at {}.
These hobbies keep me entertained and fulfilled in my spare time."""

print("\nHere is your narrative:")
print(Narrative)

with open("my_favorites.txt", "w") as file:
    file.write(Narrative)

print("\nThe narrative has been saved to 'my_favorites.txt'.")

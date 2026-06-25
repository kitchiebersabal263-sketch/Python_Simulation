# Personalized information
first_name = "Kitchie"
last_name = "Bersabal"
birth_month = "June"
favorite_quote = "The only limit to our realization of tomorrow is our doubts of today."

# 1. capitalize(): Capitalize the first letter of the favorite quote
capitalized_quote = favorite_quote.capitalize()
print("1. Capitalized Quote:", capitalized_quote)

# 2. upper(): Convert the entire first name to uppercase
upper_first_name = first_name.upper()
print("2. Uppercase First Name:", upper_first_name)

# 3. replace(): Replace all spaces in the last name with a hyphen
hyphenated_last_name = last_name.replace(" ", "-")
print("3. Hyphenated Last Name:", hyphenated_last_name)

# 4. find(): Find the index of the first occurrence of the letter "o" in the birth month
index_of_o = birth_month.find("o")
print("4. Index of 'o' in Birth Month (June):", index_of_o)  # If not found, returns -1

# 5. count(): Count the number of times the word "our" appears in the favorite quote
our_count = favorite_quote.count("our")
print("5. Count of 'our' in Favorite Quote:", our_count)

# 6. swapcase(): Swap the case of all letters in the favorite quote
swapped_case_quote = favorite_quote.swapcase()
print("6. Swapcase Quote:", swapped_case_quote)

# 7. strip(): Strip any leading or trailing spaces from the last name (if any)
stripped_last_name = last_name.strip()
print("7. Stripped Last Name:", stripped_last_name)

# Sequential application: Combine transformed data
combined_string = upper_first_name + " " + hyphenated_last_name + " says, '" + capitalized_quote + "'"
print("Combined Output:", combined_string)

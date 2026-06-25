# Initialize the default passcode (at least 35 characters)
default_passcode = "arBWmg...>?#(*&091232gaseXdsxgdsaRWEXfsx"

# User's birth details and name
birth_day = 24  # Example birthday day
birth_month = 6  # Example birthday month (June)
first_name = "Kitchie"
last_name = "Bersabal"

# 1. b_day_slice: Slice the string from the beginning to birth_day number (e.g., 0 to 24)
b_day_slice = default_passcode[:birth_day]
print("b_day_slice:", b_day_slice)

# 2. iter_name: Insert a chosen special character between each letter of the first name
special_char = "@"  # You can change this to any character
iter_name = special_char.join(first_name)
print("iter_name:", iter_name)

# 3. with_my_name: Append iter_name with b_day_slice
with_my_name = iter_name + b_day_slice
print("with_my_name:", with_my_name)

# 4. new_last_name: Remove the first and last letter of the last name
new_last_name = last_name[1:-1]
print("new_last_name:", new_last_name)

# 5. con_with_lastname: Concatenate new_last_name with with_my_name
con_with_lastname = new_last_name + with_my_name
print("con_with_lastname:", con_with_lastname)

# 6. b_year_slice: Slice from the negative birth_month value to -35
b_year_slice = con_with_lastname[-birth_month:-35]
print("b_year_slice:", b_year_slice)

# 7. no_vowels: Replace all vowels in the string with a special character (e.g., '#')
vowels = "aeiouAEIOU"
no_vowels = ''.join(['#' if char in vowels else char for char in b_year_slice])
print("no_vowels:", no_vowels)

# Display the final result as the new passcode
new_passcode = no_vowels
print("Your new passcode is:", new_passcode)

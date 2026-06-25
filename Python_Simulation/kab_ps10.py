default_passcode = "KitchieBersabal_722005^March132016>"
print("Length of Default Passcode:", len(default_passcode))
birthday = 2 
birthmonth = 7 
birthyear = 2005
firstname = "Kitchie"
lastname = "Bersabal"

# 1. b_day_slice: Slice the string from the beginning to birth_day number (e.g., 0 to 24)
bdaySlice = default_passcode[:birthday]
specialChar = "/"
IterName = specialChar.join(firstname)
bdname = IterName + bdaySlice
Newlastname = lastname[1:-1]

print("bdaySlice:", bdaySlice)
print("iter_name:", IterName)
print("Bithday with my name:", bdname)
print("New Last Name:", Newlastname)

conlastname = Newlastname + bdname
print("con_with_lastname:", conlastname)

birthyearslice = conlastname[-birthmonth:-35]
print("Birth year slice:", birthyearslice)

vowels = "aeiouAEIOU"
repvowels = "&"
trnsvowels = str(maketrans(vowels, repvowels(len(vowels))))
no_vowels = birthyearslice.translate(trnsvowel)
print("no_vowels:", no_vowels)

new_passcode = no_vowels
print("Your new passcode is:", new_passcode)
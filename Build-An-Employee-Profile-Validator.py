print("-----------------------------------------  Build An Employee Profile Validator  ----------------------------------")
email = 'alice.johnson@company.com'
print(f'Email: {email}') 

at_position = email.find('@')

print('Position of @:', at_position)

username = email[:at_position]

print('Username:', username)
has_at = '@' in email 
print(f'Has @ symbol: {has_at}')

has_com = '.com' in email
print(f'Has .com: {has_com}')

messy_name ='  sARaH dAVis  '
print(f"Original name: '{messy_name}'")

clean_name = messy_name.title()

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

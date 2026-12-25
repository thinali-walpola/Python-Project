print("-----------------------------------------  Build An Employee Profile Validator  ----------------------------------")
email = 'alice.johnson@company.com'
print(f'Email: {email}') 

at_position = email.find('@')

print('Position of @:', at_position)

username = email[:at_position]

print('Username:', username)

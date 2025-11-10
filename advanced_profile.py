# --- Advanced Personal Information Manager (Week 1 Final Code) ---

# 1. Define Variables & Data Structures
my_name = "Boligorla Vengababu"
my_age = 21         # Integer
my_city = "kavali"
# Using a List [] to hold multiple distinct hobbies
my_hobbies_list = ["Reading technical books", "watchingh anime ", "Playing guitar"]

VOTING_AGE = 18  # Constant for clarity

# 2. Display Information with Formatting
print("="*30)
print("PERSONAL PROFILE SUMMARY")
print("="*30)
print(f"Name: {my_name}")
print(f"Age: {my_age} years old")
print(f"City: {my_city}")

# 3. Display List Contents using a Loop (Iterating)
print("\n--- Hobbies ---")
if my_hobbies_list:  # Check if the list is not empty
    for index, hobby in enumerate(my_hobbies_list):
        # enumerate starts counting from 0, so we add 1 for better display
        print(f"  - {hobby}")
else:
    print("  No hobbies listed yet.")

# 4. Apply Basic Logic (Conditionals)
print("\n--- Eligibility Check ---")
if my_age >= VOTING_AGE:
    print(f"Result: **Eligible to vote** (Age {my_age} >= {VOTING_AGE}).")
else:
    years_left = VOTING_AGE - my_age
    print(f"Result: **Not yet eligible to vote**. {years_left} years to go.")

print("="*30)

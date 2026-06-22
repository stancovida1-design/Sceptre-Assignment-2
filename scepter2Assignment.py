# Question 1
def encrypt_name(full_name, key):
    encrypted = ""

    for char in full_name:
        if char.isupper():
            encrypted += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
        elif char.islower():
            encrypted += chr((ord(char) - ord('a') + key) % 26 + ord('a'))
        else:
            encrypted += char

    if key % 2 == 0:
        encrypted = encrypted[::-1]

    return encrypted


def decrypt_name(encrypted_text, key):
    if key % 2 == 0:
        encrypted_text = encrypted_text[::-1]

    decrypted = ""

    for char in encrypted_text:
        if char.isupper():
            decrypted += chr((ord(char) - ord('A') - key) % 26 + ord('A'))
        elif char.islower():
            decrypted += chr((ord(char) - ord('a') - key) % 26 + ord('a'))
        else:
            decrypted += char

    return decrypted


# Main Program
full_name = "Stanley Ogbonna"
first_name = "Stanley"

key = len(first_name)

encrypted = encrypt_name(full_name, key)
decrypted = decrypt_name(encrypted, key)

print("Original :", full_name)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)



# Question 3

def calculate_average(scores_list):
    return sum(scores_list) / len(scores_list)


def get_grade(average):
    if average >= 70:
        return "A", "Excellent"
    elif average >= 60:
        return "B", "Very Good"
    elif average >= 50:
        return "C", "Good"
    elif average >= 40:
        return "D", "Pass"
    else:
        return "F", "Fail"


def rank_students(student_data):
    results = []

    for name, scores in student_data:
        average = calculate_average(scores)
        grade, remark = get_grade(average)

        results.append([name, average, grade, remark])

    # Bubble Sort (Descending)
    n = len(results)

    for i in range(n):
        for j in range(n - 1):
            if results[j][1] < results[j + 1][1]:
                results[j], results[j + 1] = results[j + 1], results[j]

    print("\nSTUDENT RANKING")
    print("-" * 50)
    print("Pos\tName\t\tAverage\tGrade")

    position = 1

    for student in results:
        print(
            f"{position}\t{student[0]}\t{student[1]:.2f}\t{student[2]}"
        )
        position += 1


# Main Program

students = [
    ("Ada", [90, 85, 88, 92]),
    ("John", [70, 65, 72, 68]),
    ("Mary", [95, 98, 97, 96]),
    ("James", [55, 60, 58, 62]),
    ("Grace", [80, 82, 85, 88])
]

rank_students(students)


#Question 4
def validate_credentials(username, password):
    errors = []

    # Username checks
    if len(username) < 6:
        errors.append("Username must be at least 6 characters.")

    if " " in username:
        errors.append("Username cannot contain spaces.")

    if not username[0].isalpha():
        errors.append("Username must start with a letter.")

    # Password checks
    if len(password) < 8:
        errors.append("Password must be at least 8 characters.")

    upper = 0
    lower = 0
    digit = 0
    special = 0

    for char in password:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
        elif char.isdigit():
            digit += 1
        else:
            special += 1

    if upper == 0:
        errors.append("Password needs an uppercase letter.")

    if lower == 0:
        errors.append("Password needs a lowercase letter.")

    if digit == 0:
        errors.append("Password needs a digit.")

    if special == 0:
        errors.append("Password needs a special character.")

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }


def generate_suggestions(password):
    tips = []

    if len(password) < 8:
        tips.append("Use at least 8 characters.")
    if not any(c.isupper() for c in password):
        tips.append("Add uppercase letters.")
    if not any(c.islower() for c in password):
        tips.append("Add lowercase letters.")
    if not any(c.isdigit() for c in password):
        tips.append("Add numbers.")
    if password.isalnum():
        tips.append("Add special characters.")

    return tips


# Test Cases
tests = [
    ("stan", "123"),
    ("stan ley", "Password1"),
    ("1stanley", "Password1!"),
    ("stanley", "password1!"),
    ("stanley", "PASSWORD1!"),
    ("stanley", "Password1!")
]

for username, password in tests:
    print("\nUsername:", username)
    print("Password:", password)

    result = validate_credentials(username, password)

    if result["valid"]:
        print("VALID")
    else:
        print("INVALID")
        for error in result["errors"]:
            print("-", error)

        print("Suggestions:")
        for tip in generate_suggestions(password):
            print("-", tip)

# Question 6

def print_pattern_table(n):

    print(f"\nMULTIPLICATION TABLES 1 TO {n}")

    for i in range(1, n + 1):
        print(f"\n--- Table {i} ---")

        for j in range(1, n + 1):
            product = i * j

            if product % 3 == 0 or product % 5 == 0 or product % 7 == 0:
                print(f"{i} x {j} = {product} *")
            else:
                print(f"{i} x {j} = {product}")

    print("\nTRIANGLE PATTERN")

    for i in range(1, n + 1):
        print("*" * i)

    print("\nSQUARE PATTERN")

    for i in range(n):
        for j in range(n):
            print("#", end=" ")
        print()


# Main Program
print_pattern_table(10)

print("\n" + "=" * 50)

print_pattern_table(15)
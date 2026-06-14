def check_password_strength(password):
    score = 0
    feedback = []
    
    # Rule 1: Length check
    if len(password) >= 12:
        score += 2
        feedback.append("✅ Good length")
    elif len(password) >= 8:
        score += 1
        feedback.append("⚠️ Okay length, but 12+ is better")
    else:
        feedback.append("❌ Too short! Use 8+ characters")
    
    # Rule 2: Numbers check
    if any(char.isdigit() for char in password):
        score += 1
        feedback.append("✅ Has numbers")
    else:
        feedback.append("❌ Add some numbers")
    
    # Rule 3: Special characters check
    special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    if any(char in special_chars for char in password):
        score += 1
        feedback.append("✅ Has special characters")
    else:
        feedback.append("❌ Add !@#$ etc")
    
    # Final rating
    if score >= 4:
        rating = "UNBREACHABLE 🔥"
    elif score >= 2:
        rating = "DECENT — but hackers still like you"
    else:
        rating = "HACK ME PLEASE 😭"
    
    return rating, feedback

# Test it - MUST be after the function
user_password = input("Enter a password to test: ")
rating, tips = check_password_strength(user_password)

print(f"\nYour password rating: {rating}")
print("Feedback:")
for tip in tips:
    print(tip)
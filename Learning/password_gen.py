import string
import secrets


def display_banner():
    """
    Displays an ASCII art banner for the password generator.
    This provides a visual introduction to the application and makes it more user-friendly.
    """
    banner = """
    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║                                                                              ║
    ║    ██████╗  █████╗ ███████╗███████╗██╗    ██╗ ██████╗ ██████╗ ██████╗      ║
    ║    ██╔══██╗██╔══██╗██╔════╝██╔════╝██║    ██║██╔═══██╗██╔══██╗██╔══██╗     ║
    ║    ██████╔╝███████║███████╗███████╗██║ █╗ ██║██║   ██║██████╔╝██║  ██║     ║
    ║    ██╔═══╝ ██╔══██║╚════██║╚════██║██║███╗██║██║   ██║██╔══██╗██║  ██║     ║
    ║    ██║     ██║  ██║███████║███████║╚███╔███╔╝╚██████╔╝██║  ██║██████╔╝     ║
    ║    ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝ ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝      ║
    ║                                                                              ║
    ║                    Secure Password Generator v1.0                            ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def get_password_length():
    """
    Prompts the user to enter the desired password length and validates the input.

    Returns:
        int: Validated password length (minimum 4 characters)

    Why it's needed:
        - Ensures the password is long enough to be secure
        - Validates user input to prevent errors
        - Provides clear feedback for invalid inputs
    """
    while True:
        try:
            length = int(input("Enter the desired password length (minimum 4): "))
            if length < 4:
                print("Password length should be at least 4 characters for security.")
                continue
            return length
        except ValueError:
            print("Please enter a valid number.")


def get_character_preferences():
    """
    Asks the user which character types they want to include in their password.

    Returns:
        tuple: Boolean values for (uppercase, lowercase, digits, symbols)

    Why it's needed:
        - Allows customization of password complexity
        - Ensures user preferences are captured
        - Provides validation for at least one character type selection
    """
    print("\nSelect character types to include:")

    # Get user preferences with validation
    uppercase = input("Include uppercase letters? (y/n): ").lower() in ['y', 'yes']
    lowercase = input("Include lowercase letters? (y/n): ").lower() in ['y', 'yes']
    digits = input("Include digits? (y/n): ").lower() in ['y', 'yes']
    symbols = input("Include symbols? (y/n): ").lower() in ['y', 'yes']

    # Ensure at least one character type is selected
    if not any([uppercase, lowercase, digits, symbols]):
        print("You must select at least one character type. Defaulting to all types.")
        return True, True, True, True

    return uppercase, lowercase, digits, symbols


def generate_character_set(uppercase, lowercase, digits, symbols):
    """
    Creates a character set based on user preferences.

    Args:
        uppercase (bool): Include uppercase letters
        lowercase (bool): Include lowercase letters
        digits (bool): Include digits
        symbols (bool): Include symbols

    Returns:
        str: String containing all allowed characters

    Why it's needed:
        - Builds a custom character pool based on user preferences
        - Ensures only selected character types are used
        - Provides flexibility in password generation
    """
    characters = ""

    if uppercase:
        characters += string.ascii_uppercase
    if lowercase:
        characters += string.ascii_lowercase
    if digits:
        characters += string.digits
    if symbols:
        characters += string.punctuation
    print(characters)
    return characters


def generate_password(length, characters):
    """
    Generates a cryptographically secure random password using the secrets module.

    Args:
        length (int): Desired password length
        characters (str): Character set to choose from

    Returns:
        str: Generated password

    Why it's needed:
        - Uses cryptographically secure random generation (secrets module)
        - More secure than random module for password generation
        - Ensures password meets length requirements
    """
    # Use secrets.choice for cryptographically secure random selection
    password = ''.join(secrets.choice(characters) for _ in range(length))
    print(password)
    return password


def ensure_password_complexity(password, uppercase, lowercase, digits, symbols):
    """
    Ensures the generated password contains at least one character from each selected type.
    If missing any required character type, it replaces characters to meet requirements.

    Args:
        password (str): Generated password to check
        uppercase (bool): Whether uppercase letters should be included
        lowercase (bool): Whether lowercase letters should be included
        digits (bool): Whether digits should be included
        symbols (bool): Whether symbols should be included

    Returns:
        str: Password that meets all complexity requirements

    Why it's needed:
        - Guarantees password meets user-specified requirements
        - Prevents edge cases where random generation might miss a character type
        - Enhances password security by ensuring diversity
    """
    # Lists to store required character types
    required_chars = []

    # Add one character from each selected type to ensure inclusion
    if uppercase:
        required_chars.append(secrets.choice(string.ascii_uppercase))
    if lowercase:
        required_chars.append(secrets.choice(string.ascii_lowercase))
    if digits:
        required_chars.append(secrets.choice(string.digits))
    if symbols:
        required_chars.append(secrets.choice(string.punctuation))

    # Convert password to list for easy modification
    password_list = list(password)

    # Replace characters at random positions with required characters
    for char in required_chars:
        # Find a random position to replace
        position = secrets.randbelow(len(password_list))
        password_list[position] = char

    return ''.join(password_list)


def get_password_count():
    """
    Asks the user how many passwords they want to generate.

    Returns:
        int: Number of passwords to generate (1-10)

    Why it's needed:
        - Allows generation of multiple passwords at once
        - Provides reasonable limits to prevent system overload
        - Validates user input for a better user experience
    """
    while True:
        try:
            count = int(input("\nHow many passwords do you want to generate? (1-10): "))
            if 1 <= count <= 10:
                return count
            else:
                print("Please enter a number between 1 and 10.")
        except ValueError:
            print("Please enter a valid number.")


def display_passwords(passwords):
    """
    Displays the generated passwords in a formatted list.

    Args:
        passwords (list): List of generated passwords

    Why it's needed:
        - Presents passwords in a clear, readable format
        - Numbers each password for easy reference
        - Improves user experience with organized output
    """
    print("\n" + "=" * 50)
    print("Generated Passwords:")
    print("=" * 50)

    for i, password in enumerate(passwords, 1):
        print(f"{i:2d}. {password}")

    print("=" * 50)


def save_passwords_to_file(passwords):
    """
    Offers to save passwords to a text file for future reference.

    Args:
        passwords (list): List of passwords to save

    Why it's needed:
        - Provides option to save passwords for later use
        - Creates a simple backup of generated passwords
        - Enhances usability for users who need to store passwords
    """
    save = input("\nDo you want to save passwords to a file? (y/n): ").lower()

    if save in ['y', 'yes']:
        filename = input("Enter filename (default: passwords.txt): ").strip()
        if not filename:
            filename = "passwords.txt"

        try:
            with open(filename, 'w') as file:
                file.write("Generated Passwords:\n")
                file.write("-" * 30 + "\n")
                for i, password in enumerate(passwords, 1):
                    file.write(f"{i:2d}. {password}\n")
            print(f"\nPasswords saved to {filename}")
        except IOError:
            print("Error: Could not save passwords to file.")


def main():
    """
    Main function that orchestrates the password generation process.
    This is the entry point of the application that calls all other functions.

    Why it's needed:
        - Controls the overall flow of the application
        - Coordinates user input collection and password generation
        - Handles the main application loop
        - Integrates all components into a cohesive user experience
    """
    # Display the application banner
    display_banner()
    print("Welcome to the Secure Password Generator!")
    print("This tool creates cryptographically secure passwords.")

    # Main application loop
    while True:
        try:
            # Step 1: Get password length from user
            length = get_password_length()

            # Step 2: Get character type preferences
            uppercase, lowercase, digits, symbols = get_character_preferences()

            # Step 3: Generate character set based on preferences
            characters = generate_character_set(uppercase, lowercase, digits, symbols)

            # Step 4: Get number of passwords to generate
            count = get_password_count()

            # Step 5: Generate the requested number of passwords
            passwords = []
            for _ in range(count):
                # Generate initial password
                password = generate_password(length, characters)
                # Ensure it meets complexity requirements
                password = ensure_password_complexity(password, uppercase, lowercase, digits, symbols)
                passwords.append(password)

            # Step 6: Display generated passwords
            display_passwords(passwords)

            # Step 7: Offer to save passwords to file
            save_passwords_to_file(passwords)

            # Step 8: Ask if user wants to generate more passwords
            again = input("\nDo you want to generate more passwords? (y/n): ").lower()
            if again not in ['y', 'yes']:
                print("\nThank you for using the Password Generator. Stay secure!")
                break

        except KeyboardInterrupt:
            print("\n\nPassword generation interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            print("Please try again.")


# Run the password generator application
if __name__ == "__main__":
    main()
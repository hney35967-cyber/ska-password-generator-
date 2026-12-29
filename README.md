# 🔐 Password Generator

A Python app that creates strong, random passwords of your chosen length. It has an animated Streamlit web interface and a simple console version.

## Features
- Password length from 4 to 64 characters
- At least one uppercase letter, lowercase letter, number and special character
- Animated scramble reveal, moving background, glowing password box and floating lock
- Color-coded characters and a length-based strength bar
- Copy icon, and balloons for passwords of 16 or more characters
- Generate as many passwords as you like

## Tech stack
| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| `random` | Secure random selection through `SystemRandom` |
| `string` | Letters, digits and symbols |
| Streamlit | Web interface |

## Project structure
```
password-generator/
├── app.py                  # Streamlit web app
├── password_generator.py   # Password logic and console version
├── requirements.txt        # Dependencies
└── README.md
```

## Getting started
```bash
pip install -r requirements.txt
streamlit run app.py
```

Console version:
```bash
python password_generator.py
```

Example:
```
Enter password length (4-64): 12
Your password: <12 random characters>
Generate another? (y/n): n
```

## How it works
1. The user chooses a password length.
2. One character is picked from each of the four groups.
3. A loop fills the remaining length from all characters combined.
4. The result is shuffled, so the first four positions don't follow a pattern.
5. The password is displayed, and the user can generate another.

## Deploy on Streamlit Community Cloud
1. Push these files to a GitHub repository.
2. Sign in at https://share.streamlit.io with GitHub.
3. Create an app and select your repository and branch.
4. Set the main file path to `app.py` and click **Deploy**.

## What I learned
- Generating random characters
- Working with strings, variables and loops
- Using Python's built-in modules
- Handling user input and invalid values

## Note
The strength bar is based only on length. The app does not save passwords to a file or database. Store yours in a password manager.

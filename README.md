# BugSense – AI Based Code Bug Explainer

BugSense is a web-based debugging assistant that helps users detect and understand coding errors in Python, Java, and C++.

## Features

* Detects syntax errors
* Detects missing colon, brackets, quotes, commas
* Detects infinite loops
* Detects unused variables
* Analyzes code complexity
* Supports Python, Java, and C++
* Bug severity classification (Low / Medium / High)
* Stores bug history using SQLite
* Export bug reports as text files
* Simple dark mode UI

## Tech Stack

* Python
* Flask
* SQLite
* HTML
* CSS

## Project Structure

BugSense/
│── app.py
│── static/
│   └── style.css
│── templates/
│   ├── index.html
│   └── history.html
│── .gitignore

## How to Run

1. Clone the repository:

git clone https://github.com/pesaramellinikhil/BugSense.git

2. Install dependencies:

pip install flask

3. Run the project:

python app.py

4. Open in browser:

http://127.0.0.1:5000

## Example Inputs

Python:
for i in range(5)
print(i)

Java:
int x = 10
System.out.println(x)

## Future Improvements

* PDF export
* More advanced bug detection
* AI-based code suggestions
* Deployment support

## Author

P. Nikhil

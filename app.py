from flask import Flask, render_template, request, send_file
import ast
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("bug_history.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT,
            result TEXT
        )
    """)

    conn.commit()
    conn.close()

def save_history(code, result):
    conn = sqlite3.connect("bug_history.db")
    c = conn.cursor()
    c.execute("INSERT INTO history (code, result) VALUES (?, ?)", (code, result))
    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect("bug_history.db")
    c = conn.cursor()
    c.execute("SELECT code, result FROM history ORDER BY id DESC")
    history = c.fetchall()
    conn.close()
    return history

def analyze_code(code, language):
    if language == "java" or language == "cpp":
        if ";" not in code:
            return "🟢 Low Severity: Missing semicolon in Java/C++."

        if "{" not in code or "}" not in code:
            return "🟢 Low Severity: Java/C++ code blocks usually use curly braces { }."

    if "while True" in code:
        return "🔴 High Severity: Possible infinite loop detected."

    lines = code.split("\n")

    for line in lines:
        if "=" in line and "==" not in line:
            var = line.split("=")[0].strip().split()[-1]

            if var and code.count(var) == 1:
                return f"""
                🟡 Medium Severity: Unused variable detected.

                Variable '{var}' is declared but never used.
                Remove it if unnecessary.
                """

    loop_count = code.count("for ") + code.count("while ")
    if_count = code.count("if ")

    if loop_count >= 3:
        return """
        🟡 Medium Severity: High complexity detected.

        Your code has many loops.
        Time complexity may be high.
        Try optimizing your logic.
        """

    if if_count >= 4:
        return """
        🟡 Medium Severity: High complexity detected.

        Too many conditions detected.
        Code readability may reduce.
        Consider simplifying logic.
        """

    if language == "python":
        try:
            ast.parse(code)
            return "No syntax errors found ✅"

        except SyntaxError as e:
            error_msg = e.msg

            if "expected ':'" in error_msg:
                lines = code.split("\n")
                lines[e.lineno - 1] = lines[e.lineno - 1].rstrip() + ":"
                fixed_code = "\n".join(lines)

                return f"""
                🟢 Low Severity: Missing colon at line {e.lineno}.

                Suggested Fix:
                {fixed_code}
                """

            elif "unexpected indent" in error_msg:
                return f"""
                🟡 Medium Severity: Indentation problem at line {e.lineno}.
                Remove extra spaces/tabs.
                """

            elif "'(' was never closed" in error_msg:
                return """
                🟢 Low Severity: Missing bracket detected.
                You forgot to close '(' in your code.

                Example:
                print(x+y)
                """

            elif "unterminated string literal" in error_msg:
                return """
                🟢 Low Severity: Missing quotation mark.

                A string was opened but not closed.
                Example:
                print("Hello")
                """

            elif "invalid syntax" in error_msg and "," not in code:
                return """
                🟢 Low Severity: Possible missing comma.

                Check if you forgot commas between values.
                Example:
                [1, 2, 3]
                """

            elif "invalid syntax" in error_msg:
                return f"""
                🟡 Medium Severity: Syntax mistake at line {e.lineno}.
                Check brackets, commas, colons, or keywords.
                """

            else:
                return f"Error at line {e.lineno}: {error_msg}"

    return "Basic check completed ✅ No major issue found."

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    code = ""

    if request.method == "POST":
        code = request.form["code"]
        language = request.form.get("language", "python")
        result = analyze_code(code, language)
        save_history(code, result)

    return render_template("index.html", result=result, code=code)

@app.route("/history")
def history():
    records = get_history()
    return render_template("history.html", records=records)

@app.route("/export")
def export_report():
    records = get_history()

    with open("bug_report.txt", "w", encoding="utf-8") as file:
        for code, result in records:
            file.write("Code:\n")
            file.write(code + "\n\n")
            file.write("Result:\n")
            file.write(result + "\n")
            file.write("-" * 40 + "\n")

    return send_file("bug_report.txt", as_attachment=True)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
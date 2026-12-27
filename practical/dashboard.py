import sqlite3
import webbrowser
import os

connection = sqlite3.connect("database/ledgernote.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM risks")
risks = cursor.fetchall()

cursor.execute("""
    SELECT risk_level, COUNT(*)
    FROM risks
    GROUP BY risk_level
""")

summary = dict(cursor.fetchall())

connection.close()

levels = ["CRITICAL", "HIGH", "MEDIUM", "LOW"]

cards = ""

for level in levels:
    count = summary.get(level, 0)

    cards += f"""
    <div class="card">
        <h2>{level}</h2>
        <h1>{count}</h1>
    </div>
    """

rows = ""

for risk in risks:
    rows += f"""
    <tr>
        <td>{risk[0]}</td>
        <td>{risk[1]}</td>
        <td>{risk[2]}</td>
        <td>{risk[3]}</td>
        <td>{risk[4]}</td>
        <td>{risk[5]}</td>
        <td>{risk[6]}</td>
    </tr>
    """

html = f"""
<!DOCTYPE html>
<html>
<head>
<title>LedgerNote Dashboard</title>

<style>
body {{
    font-family: Arial;
    background: #eef2f7;
    padding: 25px;
}}

h1 {{
    color: #17365d;
}}

.container {{
    display: flex;
    gap: 15px;
    flex-wrap: wrap;
}}

.card {{
    background: white;
    padding: 20px;
    width: 180px;
    text-align: center;
    border-radius: 10px;
}}

table {{
    width: 100%;
    background: white;
    border-collapse: collapse;
    margin-top: 25px;
}}

th, td {{
    padding: 12px;
    border: 1px solid #ddd;
    text-align: left;
}}

th {{
    background: #17365d;
    color: white;
}}
</style>
</head>

<body>

<h1>LedgerNote Cybersecurity Dashboard</h1>
<p>Risk Assessment and Monitoring System</p>

<h2>Risk Summary</h2>

<div class="container">
{cards}
</div>

<h2>Risk Records</h2>

<table>
<tr>
<th>ID</th>
<th>Risk Name</th>
<th>Likelihood</th>
<th>Impact</th>
<th>Score</th>
<th>Level</th>
<th>Recommendation</th>
</tr>

{rows}

</table>

</body>
</html>
"""

with open("dashboard.html", "w", encoding="utf-8") as file:
    file.write(html)

webbrowser.open("file://" + os.path.abspath("dashboard.html"))

print("LedgerNote Dashboard Created Successfully!")
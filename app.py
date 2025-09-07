from flask import Flask, jsonify, render_template_string
import requests

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Alton Towers Live Queue Times</title>
<style>
  body { font-family: Arial, sans-serif; margin: 20px; background: #f0f0f0; }
  h1 { text-align: center; }
  .ride { margin: 5px 0; padding: 10px; border-radius: 5px; color: white; font-weight: bold; }
  .green { background-color: #4CAF50; }
  .orange { background-color: #FF9800; }
  .red { background-color: #F44336; }
</style>
</head>
<body>
<h1>Alton Towers Live Queue Times</h1>
<div id="rides">Loading rides...</div>

<script>
async function fetchQueueTimes() {
    try {
        const res = await fetch("/queue-times");
        const rides = await res.json();
        const container = document.getElementById("rides");
        container.innerHTML = "";

        rides.forEach(r => {
            let colorClass = r.queue_time < 15 ? "green" : r.queue_time < 45 ? "orange" : "red";
            container.innerHTML += `<div class="ride ${colorClass}">${r.name}: ${r.status}, Queue: ${r.queue_time} mins</div>`;
        });
    } catch (error) {
        console.error("Failed to fetch queue times:", error);
        document.getElementById("rides").innerHTML = "Failed to load queue times.";
    }
}

setInterval(fetchQueueTimes, 60000);
fetchQueueTimes();
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/queue-times")
def queue_times():
    try:
        url = "https://queue-times.com/parks/1/queue_times.json"
        response = requests.get(url)
        response.raise_for_status()
        rides = response.json()
        return jsonify(rides)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)

import os

FRONTEND_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "frontend"
)

TEMPLATE = """<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>__TITLE__</title>
  <meta name="description" content="__DESCRIPTION__">
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-100 min-h-screen flex items-center justify-center">

<div class="bg-white p-6 rounded shadow w-full max-w-xl">
  <h1 class="text-2xl font-bold mb-4">__TITLE__</h1>
  <p class="text-gray-600 mb-4">__DESCRIPTION__</p>

  <textarea id="input" class="w-full h-32 border p-2 mb-4"></textarea>

  <button onclick="runTool()" class="bg-black text-white px-4 py-2 rounded w-full">
    Run Tool
  </button>

  <pre id="output" class="mt-4 bg-gray-100 p-3 text-sm whitespace-pre-wrap"></pre>
</div>

<script>
async function runTool() {
  const output = document.getElementById("output");

  const payload = {
    payload: {
      text: document.getElementById("input").value
    }
  };

  try {
    const res = await fetch("http://127.0.0.1:8000/run/__TOOL__", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    if (!res.ok) {
      output.textContent = "Free limit reached. Please upgrade.";
      return;
    }

    const data = await res.json();
    output.textContent = JSON.stringify(data.result, null, 2);

  } catch (err) {
    output.textContent = "Server error. Please try again.";
  }
}
</script>

</body>
</html>
"""


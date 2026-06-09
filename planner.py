<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Micro-Goal Planner</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
  <style>
    body {
      background-image: url('https://www.transparenttextures.com/patterns/gplay.png');
      background-color: #f9f9f9;
    }
    .card {
      max-width: 600px;
      margin: 2rem auto;
      padding: 2rem;
      box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
    }
    .progress {
      height: 10px;
      margin-bottom: 1rem;
    }
  </style>
</head>
<body>
<div class="container">
  <div class="card">
    <h2 class="mb-1 text-center">🎯 Micro-Goal Investment Planner</h2>
    <p class="text-muted text-center">Plan small financial goals with smart investment options</p>

    <div class="progress" id="formProgress">
      <div class="progress-bar bg-success" role="progressbar" style="width: 0%"></div>
    </div>

    <form method="POST" action="{{ url_for('plan') }}" id="goalForm">
      <div class="mb-3">
        <label for="goal_type" class="form-label">🎯 Goal Type</label>
        <select class="form-select track" id="goal_type" name="goal_type" required>
          <option value="">-- Select --</option>
          <option value="gadget">Gadget</option>
          <option value="trip">Trip</option>
          <option value="exam fee">Exam Fee</option>
          <option value="course fee">Course Fee</option>
          <option value="rent deposit">Rent Deposit</option>
        </select>
      </div>

      <div class="mb-3">
        <label for="goal_amount" class="form-label">💰 Goal Amount (in INR)</label>
        <input type="number" class="form-control track" id="goal_amount" name="goal_amount" required min="100">
      </div>

      <div class="mb-3">
        <label for="monthly_investable" class="form-label">💸 Monthly Investable Amount (in INR)</label>
        <input type="number" class="form-control track" id="monthly_investable" name="monthly_investable" required min="100">
        <div id="monthlyWarning" class="form-text text-danger"></div>
      </div>

      <div class="mb-3">
        <label for="time_horizon" class="form-label">⏳ Time Horizon (in months)</label>
        <input type="number" class="form-control track" id="time_horizon" name="time_horizon" required min="1">
        <div id="timeWarning" class="form-text text-danger"></div>
      </div>

      <div class="mb-3">
        <label class="form-label">⚖️ Risk Appetite</label>
        <div>
          <div class="form-check form-check-inline">
            <input class="form-check-input track" type="radio" name="risk_appetite" id="low" value="low" checked>
            <label class="form-check-label" for="low">Low</label>
          </div>
          <div class="form-check form-check-inline">
            <input class="form-check-input track" type="radio" name="risk_appetite" id="medium" value="medium">
            <label class="form-check-label" for="medium">Medium</label>
          </div>
          <div class="form-check form-check-inline">
            <input class="form-check-input track" type="radio" name="risk_appetite" id="high" value="high">
            <label class="form-check-label" for="high">High</label>
          </div>
        </div>
      </div>

      <button type="submit" class="btn btn-primary">🚀 Generate Investment Plan</button>
    </form>
  </div>
</div>

<script>
  const goalAmountInput = document.getElementById('goal_amount');
  const monthlyInput = document.getElementById('monthly_investable');
  const timeInput = document.getElementById('time_horizon');
  const monthlyWarning = document.getElementById('monthlyWarning');
  const timeWarning = document.getElementById('timeWarning');
  const trackFields = document.querySelectorAll('.track');
  const progressBar = document.querySelector('.progress-bar');

  function validateTimeHorizon() {
    const goal = parseInt(goalAmountInput.value);
    const monthly = parseInt(monthlyInput.value);
    const time = parseInt(timeInput.value);

    if (!goal || !monthly || !time) return;
    const minMonths = Math.ceil(goal / monthly);

    monthlyWarning.textContent = monthly < 100 ? "⚠️ Monthly investable amount should be at least ₹100." : "";
    timeWarning.textContent = time < minMonths ? `⚠️ Time horizon too short. Minimum required is ${minMonths} months.` : "";
  }

  function updateProgress() {
    let filled = 0;
    const inputsChecked = new Set();
    trackFields.forEach(field => {
      if (field.type === "radio" && field.checked) {
        inputsChecked.add("radio");
      } else if (field.value && field.value !== "") {
        filled++;
      }
    });
    const totalFilled = filled + inputsChecked.size;
    const percent = Math.min(100, Math.round((totalFilled / 5) * 100));
    progressBar.style.width = percent + "%";
  }

  trackFields.forEach(el => {
    el.addEventListener('input', () => {
      validateTimeHorizon();
      updateProgress();
    });
    if (el.type === 'radio') {
      el.addEventListener('change', updateProgress);
    }
  });
</script>
</body>
</html>





this is for goal progression








<!DOCTYPE html>
<html lang="en" data-bs-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Investment Plan Result</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
  <style>
    body {
      background-image: url('https://www.transparenttextures.com/patterns/gplay.png');
      background-color: #f9f9f9;
      background-repeat: repeat;
    }
    body.dark-mode {
      background-color: #121212;
      color: #f5f5f5;
    }
    .dark-mode .card,
    .dark-mode .form-select,
    .dark-mode .form-control,
    .dark-mode .accordion-button {
      background-color: #1e1e1e;
      color: #e0e0e0;
    }
    .dark-mode .accordion-button::after {
      filter: invert(1);
    }
    .dark-mode .alert {
      background-color: #2c2c2c;
      color: #fff;
    }
    .highlight-card {
      border: 2px solid gold;
      box-shadow: 0 0 15px rgba(255, 215, 0, 0.6);
    }
    .sticky-bar {
      position: sticky;
      top: 0;
      z-index: 1020;
      background-color: #f8f9fa;
      padding: 0.5rem;
    }
    .dark-mode .sticky-bar {
      background-color: #1e1e1e;
    }
    .fade-card {
      transition: transform 0.3s ease, opacity 0.3s ease;
    }
    .fade-card:hover {
      transform: scale(1.02);
      opacity: 0.95;
    }
    .accordion-collapse {
      transition: max-height 0.4s ease, opacity 0.4s ease;
      overflow: hidden;
    }
   @keyframes fadeInUp {
    from {
      opacity: 0;
      transform: translateY(30px);
    }
    to {
      opacity: 1;
      transform: translateY(0);
    }
  }
  .animate-fade {
    animation: fadeInUp 0.6s ease-out;
  }
  </style>
</head>
<body>
<div class="container mt-4 animate-fade">
  <div class="d-flex justify-content-between align-items-center mb-3">
    <h2 class="mb-0">📊 Your Investment Plan</h2>
    <button class="btn btn-sm btn-outline-secondary" onclick="toggleTheme()">🌙/☀️</button>
  </div>

  <div class="alert alert-info">
    <strong>🎯 Goal:</strong> {{ goal_type }}<br>
    <strong>💰 Amount:</strong> ₹{{ goal_amount }}<br>
    <strong>💸 Monthly Investment:</strong> ₹{{ monthly_investable }}<br>
    <strong>⏳ Time Horizon:</strong> {{ time_horizon }} months
  </div>

  {% if warning %}
    <div class="alert alert-warning">⚠️ {{ warning }}</div>
  {% endif %}

  {% if suggestions %}
  <div class="sticky-bar d-flex flex-wrap justify-content-between align-items-center mb-3 border-bottom gap-2">
    <div>
      <label for="sortSelect">Sort By:</label>
      <select id="sortSelect" class="form-select d-inline-block" style="max-width: 200px;">
        <option value="returns">📈 Returns</option>
        <option value="gain">💹 Gain</option>
        <option value="projected_savings">📊 Projected Savings</option>
        <option value="name">🔤 Name (A-Z)</option>
      </select>
    </div>
    <div>
      <label class="me-2">Filter:</label>
      <input type="checkbox" class="form-check-input filter-check" value="FD" checked> FDs
      <input type="checkbox" class="form-check-input filter-check" value="RD" checked> RDs
      <input type="checkbox" class="form-check-input filter-check" value="Bond" checked> Bonds
      <input type="checkbox" class="form-check-input filter-check" value="Fund" checked> MFs
    </div>
  </div>

  <div id="cardView">
    <div class="accordion" id="productAccordion">
      {% for group in ['FD', 'RD', 'Bond', 'Fund'] %}
      {% set group_items = [] %}
{% for suggestion in suggestions %}
  {% if group in suggestion.product_type %}
    {% do group_items.append(suggestion) %}
  {% endif %}
{% endfor %}

        <div class="accordion-item section-wrapper" data-group="{{ group }}">
          <h2 class="accordion-header" id="heading-{{ group }}">
            <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#collapse-{{ group }}" aria-expanded="false" aria-controls="collapse-{{ group }}">
              {% if group == 'FD' %}🏦 FDs
              {% elif group == 'RD' %}📆 RDs
              {% elif group == 'Bond' %}📜 Bonds
              {% elif group == 'Fund' %}📈 MFs
              {% else %}📁 {{ group }}s
              {% endif %}
            </button>
          </h2>
          <div id="collapse-{{ group }}" class="accordion-collapse collapse" data-bs-parent="#productAccordion">
            <div class="accordion-body">
              <div class="row suggestion-group" id="group-container-{{ group }}">
                {% for suggestion in suggestions if group in suggestion.product_type %}
                  <div class="col-md-6 suggestion-card fade-card" data-group="{{ group }}" 
                       data-returns="{{ suggestion.returns }}" 
                       data-gain="{{ suggestion.gain }}" 
                       data-projected_savings="{{ suggestion.projected_savings }}" 
                       data-name="{{ suggestion.name }}">
                    <div class="card mb-4 {% if suggestion == highlight %}highlight-card{% endif %}">
                      <div class="card-header bg-primary text-white">
                        <strong>{{ suggestion.name }}</strong><br>
                        <small>
                          {% if 'FD' in suggestion.product_type %}🏦
                          {% elif 'RD' in suggestion.product_type %}📆
                          {% elif 'Bond' in suggestion.product_type %}📜
                          {% elif 'Fund' in suggestion.product_type %}📈
                          {% else %}📁{% endif %} {{ suggestion.product_type }}
                        </small>
                      </div>
                      <div class="card-body">
                        <p><strong title="Annualized return from investment">📈 Returns:</strong> {{ suggestion.returns }}% p.a.</p>
                        <p><strong title="Investment period required">⏳ Tenure:</strong> {{ suggestion.tenure }}</p>
                        <p><strong title="Minimum amount to invest per scheme">💵 Min Investment:</strong> {{ suggestion.min_investment }}</p>
                        <p><strong title="Basic documents typically required to invest">📃 Documents:</strong> {{ suggestion.documents }}</p>
                        <p><strong title="Where/how you can invest in this">🌐 How to Invest:</strong> {{ suggestion.how_to_invest }}</p>
                        <p><strong title="Why this investment is safe (Govt. or AAA rated)">🔒 Why Safe:</strong> {{ suggestion.why_safe }}</p>
                        <hr>
                        <p><strong title="Total amount you may receive at maturity">📊 Projected Savings:</strong> ₹{{ suggestion.projected_savings }}</p>
                        <p><strong title="Profit over your total investment">💹 Gain:</strong> ₹{{ suggestion.gain }}</p>
                        {% if suggestion == highlight %}<div class="badge bg-success">🏆 Top Performer</div>{% endif %}
                      </div>
                    </div>
                  </div>
                {% endfor %}
              </div>
            </div>
          </div>
        </div>
      {% endfor %}
    </div>
  </div>

  {% else %}
    <div class="alert alert-secondary">No suitable investments found based on your inputs.</div>
  {% endif %}

  <a href="/" class="btn btn-secondary mt-4">🔙 Back</a>
</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
<script>
function toggleTheme() {
  const html = document.documentElement;
  const isDark = html.getAttribute("data-bs-theme") === "dark";
  html.setAttribute("data-bs-theme", isDark ? "light" : "dark");
  document.body.classList.toggle("dark-mode", !isDark);
  localStorage.setItem("theme", !isDark ? "dark" : "light");
}

document.addEventListener("DOMContentLoaded", function () {
  if (localStorage.getItem("theme") === "dark") {
    toggleTheme();
  }

  const tooltipList = [].slice.call(document.querySelectorAll('[title]'));
  tooltipList.forEach(function (el) {
    new bootstrap.Tooltip(el);
  });

  document.getElementById("sortSelect").addEventListener("change", function () {
    const sortBy = this.value;
    ["FD", "RD", "Bond", "Fund"].forEach(group => {
      const container = document.getElementById("group-container-" + group);
      if (!container) return;
      const cards = Array.from(container.querySelectorAll(".suggestion-card"));

      cards.sort((a, b) => {
        if (sortBy === "name") return a.dataset.name.localeCompare(b.dataset.name);
        return parseFloat(b.dataset[sortBy]) - parseFloat(a.dataset[sortBy]);
      });

      cards.forEach(card => container.appendChild(card));
    });
  });

  document.querySelectorAll(".filter-check").forEach(checkbox => {
    checkbox.addEventListener("change", () => {
      document.querySelectorAll(".section-wrapper").forEach(section => {
        const group = section.getAttribute("data-group");
        const isChecked = document.querySelector(`.filter-check[value="${group}"]`).checked;
        section.style.display = isChecked ? "block" : "none";
      });
    });
  });
});
</script>
</body>
</html>





this is for result.html
from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'atharv_secret_key'  # Required for flash messages

# --- DATA CONFIGURATION (HARDCODED) ---
INFO = {
    "name": "Atharva Thakur",
    "role": "Aeronautical Engineer & Tech Enthusiast",
    "tagline": "Bridging the gap between Aerodynamics and Digital Innovation.",
    "bio": "I am a passionate engineer transitioning from Electronics to Aeronautics. With a strong foundation from COEP and advanced studies at Purdue, I specialize in computational fluid dynamics, system design, and software integration.",
    "email": "contact@atharvthakur.com",
    "linkedin": "https://www.linkedin.com/in/atharva-thakur-92339a248/",
    "github": "https://github.com/atharvthakur"
}

EDUCATION = [
    {
        "institution": "Purdue University",
        "degree": "MS in Aeronautics & Astronautics",
        "year": "2025 - 2027",
        "desc": "Focusing on Aerodynamics and Propulsion systems. Research Assistant in High-Speed Compressible Flows.",
        "icon": "fa-plane-departure"
    },
    {
        "institution": "COEP Tech University",
        "degree": "B.Tech in E&TC Engineering",
        "year": "2020 - 2024",
        "desc": "Graduated with Honors. Capstone project on drone telemetry and embedded systems.",
        "icon": "fa-microchip"
    }
]

SKILLS = [
    {"name": "Python", "icon": "fa-brands fa-python"},
    {"name": "Flask", "icon": "fa-solid fa-pepper-hot"},
    {"name": "CFD / ANSYS", "icon": "fa-solid fa-wind"},
    {"name": "MATLAB", "icon": "fa-solid fa-code"},
    {"name": "C++", "icon": "fa-solid fa-c"},
    {"name": "Aerodynamics", "icon": "fa-solid fa-plane-up"},
]

PROJECTS = [
    {
        "title": "Autonomous Drone Telemetry",
        "category": "Embedded Systems",
        "description": "Real-time data transmission system for long-range UAVs using LoRaWAN and Python data visualization.",
        "tech": ["Python", "C++", "IoT"],
        "link": "#"
    },
    {
        "title": "Airfoil Flow Simulation",
        "category": "Aeronautics",
        "description": "Computational Fluid Dynamics (CFD) analysis of supercritical airfoils at transonic speeds.",
        "tech": ["ANSYS", "MATLAB", "Python"],
        "link": "#"
    },
    {
        "title": "Portfolio Engine",
        "category": "Web Dev",
        "description": "A high-performance personal portfolio built with Flask and Jinja2 featuring glassmorphism UI.",
        "tech": ["Flask", "HTML/CSS", "Jinja2"],
        "link": "#"
    }
]

# --- ROUTES ---

@app.route('/')
def index():
    return render_template('index.html', info=INFO, education=EDUCATION, skills=SKILLS, projects=PROJECTS[:2]) 

@app.route('/projects')
def projects():
    return render_template('projects.html', info=INFO, projects=PROJECTS)

@app.route('/contact', methods=['POST'])
def contact():
    # Since we have no DB, we just simulate sending an email
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')
    
    # Logic to send email would go here (e.g., using Flask-Mail)
    
    flash(f"Thanks {name}! Your message has been sent successfully.", "success")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
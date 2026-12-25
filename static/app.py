from flask import Flask, render_template

app = Flask(__name__)

# --- DATA CONFIGURATION (HARDCODED) ---
INFO = {
    "name": "Atharva Thakur",
    "role": "Aerospace(Autonomy & Control) Engineer",
    "tagline": "I teach robots where they are, where to go, and how to get there. (Guidance, navigation, and control.)",
    "bio": "I'm an Aerospace engineering master's student at Purdue, working at the PURT lab on H-infinity control and exploring how to combine it with Reinforcement learning to keep drones stable. Before that, I led the autonomy and control stack for a self-driving robot, sponsored by NXP Semiconductors.",
    "email": "thakur67@purdue.edu",
    "linkedin": "https://www.linkedin.com/in/atharva-thakur-92339a248/",
    "github": "https://github.com/Atharvaketo",
}

EDUCATION = [
    {
        "institution": "Purdue University",
        "degree": "MS in Aerospace Engineering, Autonomy and Control",
        "year": "Aug 2026 - Present",
        "desc": "Coursework: Estimation and Control Laboratory, Attitude Determination and Control, Numerical Analysis.",
        "icon": "fa-plane-departure",
    },
    {
        "institution": "COEP Technological University",
        "degree": "B.Tech in Electronics and Telecommunication Engineering",
        "year": "May 2021 - May 2025",
        "desc": "GPA: 3.50 / 4.00",
        "icon": "fa-microchip",
    },
]

EXPERIENCE = [
    {
        "title": "Incoming Graduate Teaching Assistant, Aerospace Control Systems",
        "org": "Purdue University",
        "year": "Jan 2027 - May 2027",
        "desc": "Lab instruction on feedback control experiments, inverted pendulum using LQR control.",
        "icon": "fa-chalkboard-user",
    },
    {
        "title": "Controls and Simulation Intern",
        "org": "Bharat Forge Aerospace",
        "year": "Apr 2025 - Jul 2025",
        "desc": "Sensorless field-oriented motor control for a turbojet starter-generator in Simulink, using a sliding-mode observer.",
        "icon": "fa-gears",
    },
    {
        "title": "Systems Integration & Test Intern",
        "org": "DRDO",
        "year": "May 2024 - Jul 2024",
        "desc": "C++/Qt interface for real-time data logging in aerospace cable harness tests.",
        "icon": "fa-plug-circle-check",
    },
]

SKILLS = [
    {"name": "Control Design", "icon": "fa-solid fa-sliders"},
    {"name": "Kalman Filtering", "icon": "fa-solid fa-wave-square"},
    {"name": "Path Planning", "icon": "fa-solid fa-route"},
    {"name": "Sensor Fusion", "icon": "fa-solid fa-satellite-dish"},
    {"name": "Computer Vision", "icon": "fa-solid fa-eye"},
    {"name": "ROS 2 / Gazebo", "icon": "fa-solid fa-robot"},
    {"name": "MATLAB / Simulink", "icon": "fa-solid fa-chart-line"},
    {"name": "Python", "icon": "fa-brands fa-python"},
    {"name": "C++", "icon": "fa-solid fa-code"},
]

# The first 3 projects also show on the home page.
# "link": leave "" to hide the button. "image": a file name in static/images/projects/
PROJECTS = [
    {
        "title": "Autonomous Smart Car",
        "category": "NXP Smart Car Challenge | Top 5",
        "description": "Led the controls and autonomy team. A smart robot car capable of traffic sign detection with YOLOv5n at 95.7% precision and 40 ms latency, camera-LiDAR fusion for lane tracking and obstacle avoidance using OpenCV, deployed on the ARM microcontroller.",
        "tech": ["ROS 2", "YOLO", "LiDAR", "Gazebo", "OpenCV"],
        "link": "https://www.authorea.com/doi/full/10.22541/au.175388109.98080427/v1",
        "link_text": "Read the preprint",
        "images": ["buggy.jpeg", "NXP2.jpeg", "SIM1.jpeg"],
    },
    {
        "title": "Path Planning with Moving Obstacles",
        "category": "Robotics | Purdue team lab",
        "description": "A* path planning on a physical rover. It replanned after 3 mid-run obstacle moves across two tests and kept the 0.45 m clearance in the logged data.",
        "tech": ["RRT*", "MATLAB", "Motion planning"],
        "link": "",
        "link_text": "",
        "videos": [
            {"file": "replanning.mp4", "caption": "Replanning around a moved obstacle (3x speed)"},
        ],
    },
    {
        "title": "Spacecraft Attitude Control System (ADCS)",
        "category": "Spacecraft GNC | Purdue course project",
        "description": "Designed an attitude determination and control system: an MEKF estimates attitude from star camera and gyro measurements, and a Lyapunov-based controller drives the reaction wheels.",
        "tech": ["Kalman Filtering", "Lyapunov stability", "Torque Control", "Quaternions"],
        "link": "",
        "link_text": "",
        "videos": [
            {"file": "adcs.mp4", "caption": "Simulation: reaction wheels turning a satellite to its target (6x speed)"},
        ],
    },
    {
        "title": "Robust Flight Control",
        "category": "Graduate thesis | In progress",
        "description": "H-infinity loop shaping for attitude control, with gradient-based controller tuning in CasADi on drone dynamics. Currently exploring reinforcement learning to tune the controller gains while meeting singular value bounds at low and high frequencies.",
        "tech": ["H-infinity", "Reinforcement Learning", "Rumoca", "Modelica"],
        "link": "",
        "link_text": "",
        "videos": [
            {"file": "h-infinity-yaw.mp4", "caption": "Simulation: H-infinity control correcting a drone's yaw after gusts"},
        ],
    },
    {
        "title": "Multi-Robot Formation Control",
        "category": "Multi-agent systems | Purdue team lab",
        "description": "Graph Laplacian consensus that brings 3 simulated robots into a 1 m triangle with under 0.1% spacing error in 269 iterations.",
        "tech": ["Consensus control", "Graph theory", "MATLAB"],
        "link": "",
        "link_text": "",
        "videos": [
            {"file": "formation.mp4", "caption": "Simulation: three robots forming a 1 m triangle"},
        ],
    },
    {
        "title": "Pursuit-Evasion on Physical Robots",
        "category": "Multi-agent systems | Purdue team lab",
        "description": "MPC-controlled chaser robot that evaluates 169 candidate control sequences per update over a 1.4 s horizon and intercepted the evader in 6 seconds, with Qualisys motion capture feedback.",
        "tech": ["MATLAB", "Qualisys", "Feedback control"],
        "link": "",
        "link_text": "",
        "videos": [
            {"file": "chase.mp4", "caption": "One robot chasing another in the lab"},
        ],
    },
    {
        "title": "Lunar Radiation Modeling",
        "category": "Machine learning | Research",
        "description": "Predicted lunar surface radiation with 81.47% accuracy from NASA OLTARIS and CRaTER datasets. Endorsed at International Space Station Research and Development Conference (2023) and published in American Journal of Astronomy and Astrophysics (2024).",
        "tech": ["Python", "ARIMA", "PCA"],
        "link": "https://www.researchgate.net/publication/384442795_Assessment_of_Background_Radiation_Levels_on_the_Lunar_Surface_and_Mapping_the_Lunar_Albedos",
        "link_text": "Read the full paper",
        "videos": [
            {"file": "moon.mp4", "caption": "Illustration: cosmic rays hitting the Moon. Colors show surface brightness, not radiation data"},
        ],
    },
]

# --- ROUTES ---

@app.route('/')
def index():
    return render_template('index.html', info=INFO, education=EDUCATION, experience=EXPERIENCE, skills=SKILLS, projects=PROJECTS)

@app.route('/projects/')
def projects():
    return render_template('projects.html', info=INFO, projects=PROJECTS)

if __name__ == '__main__':
    app.run()

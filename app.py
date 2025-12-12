from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Project data
projects = [
    {
        'id': 1,
        'title': 'Guardian Helmet System',
        'category': 'IoT & Safety',
        'description': 'A safety-enhancing wearable device for motorcycle riders integrating IoT sensors and microcontrollers.',
        'features': [
            'Real-time accident detection',
            'Location monitoring',
            'Emergency alert capabilities',
            'Web dashboard for monitoring and data visualization'
        ],
        'tech_stack': ['IoT', 'Microcontrollers', 'Web Dashboard', 'Real-time Monitoring']
    },
    {
        'id': 2,
        'title': 'Barangay Digitalized Blotter & Summon System',
        'category': 'Web Application',
        'description': 'A modernization project replacing manual blotter encoding with a centralized digital system.',
        'features': [
            'Recording of complaints and incidents',
            'Automated summons generation',
            'Secure data storage',
            'Improved record accuracy and accessibility'
        ],
        'tech_stack': ['PHP', 'MySQL', 'Web Development']
    },
    {
        'id': 3,
        'title': 'AI-Powered Attendance System',
        'category': 'AI & Machine Learning',
        'description': 'An automated attendance platform using AI-driven facial recognition technology.',
        'features': [
            'Face detection through camera input',
            'Automatic attendance logging',
            'Proxy attendance prevention',
            'Dashboard for attendance management'
        ],
        'tech_stack': ['OpenCV', 'Machine Learning', 'Python', 'Computer Vision']
    }
]

# Skills data
skills = [
    {
        'name': 'HTML, CSS, JavaScript',
        'level': 90,
        'description': 'Responsive websites, UI components, animations, DOM manipulation, CSS Grid/Flexbox'
    },
    {
        'name': 'PHP + MySQL',
        'level': 85,
        'description': 'Backend development, CRUD systems, authentication, optimized queries, SQL injection prevention'
    },
    {
        'name': 'Angular',
        'level': 80,
        'description': 'SPA development, components, routing, services, reactive forms, REST API integration'
    },
    {
        'name': 'Node.js',
        'level': 80,
        'description': 'Express.js, RESTful APIs, middleware, database integration, JWT authentication'
    },
    {
        'name': 'UI/UX Prototyping',
        'level': 85,
        'description': 'Figma, Canva, wireframes, user-centered design, visual hierarchy, usability'
    }
]

@app.route('/')
def index():
    return render_template('index.html', projects=projects, skills=skills)

@app.route('/api/projects')
def get_projects():
    return jsonify(projects)

@app.route('/api/skills')
def get_skills():
    return jsonify(skills)

if __name__ == '__main__':
    app.run(debug=True)
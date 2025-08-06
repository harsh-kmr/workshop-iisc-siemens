from flask import Flask, render_template
import csv
import os

app = Flask(__name__)

# Workshop data
WORKSHOP_DATA = {
    'title': 'Workshop on Artificial Intelligence in Precision Medicine',
    'subtitle': 'IISc-Siemens Collaborative Workshop 2025',
    'about': '''This intensive workshop brings together leading researchers and industry experts 
    to explore the latest developments in artificial intelligence and machine learning. 
    Participants will engage with cutting-edge research, hands-on sessions, and 
    collaborative projects that bridge academic excellence with industrial innovation.''',
    'scope': [
        'Deep Learning Architectures and Applications',
        'Computer Vision and Image Processing',
        'Natural Language Processing and Understanding',
        'Reinforcement Learning and Decision Making',
        'AI Ethics and Responsible AI Development',
        'Industry 4.0 and AI Integration in Manufacturing'
    ],
    'speakers': [
        {
            'name': 'Dr. Priya Sharma',
            'title': 'Professor, Department of Computer Science, IISc',
            'expertise': 'Deep Learning and Neural Networks',
            'image': 'speaker1.jpg'
        },
        {
            'name': 'Dr. Michael Weber',
            'title': 'Senior Research Scientist, Siemens Technology',
            'expertise': 'Industrial AI and Automation',
            'image': 'speaker2.jpg'
        },
        {
            'name': 'Dr. Rajesh Kumar',
            'title': 'AI Research Lead, IISc',
            'expertise': 'Computer Vision and Robotics',
            'image': 'speaker3.jpg'
        },
        {
            'name': 'Dr. Anna Mueller',
            'title': 'Director of AI Innovation, Siemens',
            'expertise': 'AI Ethics and Responsible AI',
            'image': 'speaker4.jpg'
        }
    ]
}

SCHEDULE_DATA = {
    'day1': {
        'date': 'August 15, 2025',
        'title': 'Day 1: Foundations and Theory',
        'sessions': [
            {'time': '09:00 - 09:30', 'event': 'Registration and Welcome Coffee'},
            {'time': '09:30 - 10:30', 'event': 'Opening Keynote: The Future of AI', 'speaker': 'Dr. Priya Sharma'},
            {'time': '10:30 - 11:00', 'event': 'Coffee Break'},
            {'time': '11:00 - 12:00', 'event': 'Deep Learning Fundamentals', 'speaker': 'Dr. Rajesh Kumar'},
            {'time': '12:00 - 13:00', 'event': 'Lunch Break'},
            {'time': '13:00 - 14:00', 'event': 'Neural Network Architectures', 'speaker': 'Dr. Priya Sharma'},
            {'time': '14:00 - 15:00', 'event': 'Hands-on Session: Building Neural Networks'},
            {'time': '15:00 - 15:30', 'event': 'Tea Break'},
            {'time': '15:30 - 16:30', 'event': 'Computer Vision Applications', 'speaker': 'Dr. Rajesh Kumar'},
            {'time': '16:30 - 17:00', 'event': 'Day 1 Wrap-up and Q&A'}
        ]
    },
    'day2': {
        'date': 'August 16, 2025',
        'title': 'Day 2: Applications and Industry Integration',
        'sessions': [
            {'time': '09:00 - 09:30', 'event': 'Welcome and Day 2 Overview'},
            {'time': '09:30 - 10:30', 'event': 'AI in Industrial Settings', 'speaker': 'Dr. Michael Weber'},
            {'time': '10:30 - 11:00', 'event': 'Coffee Break'},
            {'time': '11:00 - 12:00', 'event': 'Responsible AI and Ethics', 'speaker': 'Dr. Anna Mueller'},
            {'time': '12:00 - 13:00', 'event': 'Lunch Break'},
            {'time': '13:00 - 14:30', 'event': 'Industry 4.0 Case Studies', 'speaker': 'Dr. Michael Weber'},
            {'time': '14:30 - 15:00', 'event': 'Tea Break'},
            {'time': '15:00 - 16:00', 'event': 'Project Presentations by Participants'},
            {'time': '16:00 - 16:30', 'event': 'Panel Discussion: Future Collaborations'},
            {'time': '16:30 - 17:00', 'event': 'Closing Ceremony and Certificate Distribution'}
        ]
    }
}

@app.route('/')
def home():
    return render_template('home.html', data=WORKSHOP_DATA)

@app.route('/schedule')
def schedule():
    return render_template('schedule.html', schedule=SCHEDULE_DATA)

@app.route('/registration')
def registration():
    # Google Form URL (dummy)
    form_url = "https://forms.google.com/workshop-registration"
    return render_template('registration.html', form_url=form_url)

@app.route('/selected-candidates')
def selected_candidates():
    candidates = []
    csv_file = os.path.join('data', 'selected_candidates.csv')
    
    if os.path.exists(csv_file):
        with open(csv_file, 'r', newline='', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            candidates = list(csv_reader)
    
    return render_template('selected_candidates.html', candidates=candidates)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

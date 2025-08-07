from flask import Flask, render_template
import csv
import os

app = Flask(__name__)

# Workshop data
WORKSHOP_DATA = {
    'title': 'Workshop on Artificial Intelligence in Precision Medicine',
    'subtitle': 'Open to all Students and Early Career Researchers Interested in Medical Imaging',
    'about': '''The workshop convenes experts in AI for medical imaging and public health 
    to highlight recent advances in precision medicine. It focusses on AI's role in 
    enhancing patient care and public health outcomes.''',
    'scope': [
        'Keynote addresses from experts in AI & precision medicine',
        'Reconstruction, registration, segmentation on various modalities',
        'Population-level probabilistic modelling',
        'Applications like computer-aided diagnosis, therapeutic planning and follow-up',
        'Hands-on sessions on Medical Imaging AI Methods & Tools'
    ],
    'speakers': [
        {
            'name': 'Prof. M Tanveer',
            'title': 'Professor, Department of Mathematics, Indian Institute of Technology Indore',
            'expertise': 'IEEE CIS Distinguished Lecturer, INSA Distinguished Lecture Fellow, INSA Associate Fellow and SERB Ramanujan Fellow',
            'bio': 'OPTImization for MAchine Learning (OPTIMAL) Research Lab',
            'bio_url': 'https://mtanveer.profiles.iiti.ac.in/leader.php',
            'image': 'https://mtanveer.profiles.iiti.ac.in/images/Tanveer.jpg'
        }
    ]
}

SCHEDULE_DATA = {
    'day1': {
        'date': 'September 11, 2025',
        'title': 'Day 1',
        'sessions': [
            {'time': 'TBA', 'event': 'Schedule to be updated soon'},
        ]
    },
    'day2': {
        'date': 'September 12, 2025',
        'title': 'Day 2',
        'sessions': [
            {'time': 'TBA', 'event': 'Schedule to be updated soon'},
        ]
    }
}

# Original schedule format for reference:
# SCHEDULE_DATA = {
#     'day1': {
#         'date': 'September 11, 2025',
#         'title': 'Day 1: Workshop Sessions',
#         'sessions': [
#             {'time': '09:00 - 09:30', 'event': 'Registration and Welcome Coffee'},
#             {'time': '09:30 - 10:30', 'event': 'Opening Keynote: The Future of AI', 'speaker': 'Dr. Priya Sharma'},
#             {'time': '10:30 - 11:00', 'event': 'Coffee Break'},
#             {'time': '11:00 - 12:00', 'event': 'Deep Learning Fundamentals', 'speaker': 'Dr. Rajesh Kumar'},
#             {'time': '12:00 - 13:00', 'event': 'Lunch Break'},
#             {'time': '13:00 - 14:00', 'event': 'Neural Network Architectures', 'speaker': 'Dr. Priya Sharma'},
#             {'time': '14:00 - 15:00', 'event': 'Hands-on Session: Building Neural Networks'},
#             {'time': '15:00 - 15:30', 'event': 'Tea Break'},
#             {'time': '15:30 - 16:30', 'event': 'Computer Vision Applications', 'speaker': 'Dr. Rajesh Kumar'},
#             {'time': '16:30 - 17:00', 'event': 'Day 1 Wrap-up and Q&A'}
#         ]
#     },
#     'day2': {
#         'date': 'September 12, 2025',
#         'title': 'Day 2: Poster Sessions',
#         'sessions': [
#             {'time': '09:00 - 09:30', 'event': 'Welcome and Day 2 Overview'},
#             {'time': '09:30 - 10:30', 'event': 'AI in Industrial Settings', 'speaker': 'Dr. Michael Weber'},
#             {'time': '10:30 - 11:00', 'event': 'Coffee Break'},
#             {'time': '11:00 - 12:00', 'event': 'Responsible AI and Ethics', 'speaker': 'Dr. Anna Mueller'},
#             {'time': '12:00 - 13:00', 'event': 'Lunch Break'},
#             {'time': '13:00 - 14:30', 'event': 'Industry 4.0 Case Studies', 'speaker': 'Dr. Michael Weber'},
#             {'time': '14:30 - 15:00', 'event': 'Tea Break'},
#             {'time': '15:00 - 16:00', 'event': 'Project Presentations by Participants'},
#             {'time': '16:00 - 16:30', 'event': 'Panel Discussion: Future Collaborations'},
#             {'time': '16:30 - 17:00', 'event': 'Closing Ceremony and Certificate Distribution'}
#         ]
#     }
# }

@app.route('/')
def home():
    return render_template('home.html', data=WORKSHOP_DATA)

@app.route('/schedule')
def schedule():
    return render_template('schedule.html', schedule=SCHEDULE_DATA)

@app.route('/registration')
def registration():
    # Google Form URLs
    form_url = "https://forms.gle/WZJ5ZG8TZ22F6FYV6"  # Short URL for external link
    embed_url = "https://docs.google.com/forms/d/e/1FAIpQLSea6FSMJYQgVI5488sklrNo5bGrkG9uz4HpnW9TRmXmkMjA-w/viewform?embedded=true"
    return render_template('registration.html', form_url=form_url, embed_url=embed_url)

@app.route('/selected-candidates')
def selected_candidates():
    candidates = []
    csv_file = os.path.join('data', 'selected_candidates.csv')
    
    if os.path.exists(csv_file):
        with open(csv_file, 'r', newline='', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            candidates = list(csv_reader)
    
    return render_template('selected_candidates.html', candidates=candidates)

@app.route('/flyer')
def flyer():
    return render_template('flyer.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

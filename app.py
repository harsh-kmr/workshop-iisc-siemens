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
    'location': {
        'venue': 'CDS, IISc (SERC Auditorium, IISc)',
        'address': 'Indian Institute of Science, Bangalore, Karnataka, India',
        'map_url': 'https://maps.app.goo.gl/6KbWYLzkqYbzJac39?g_st=aw'
    },
    'scope': [
        'Keynote addresses from experts in AI & precision medicine',
        'Reconstruction, registration, segmentation on various modalities',
        'Population-level probabilistic modelling',
        'Applications like computer-aided diagnosis, therapeutic planning and follow-up',
        'Hands-on sessions on Medical Imaging AI Methods & Tools'
    ],
    'speakers': [
        {
            'name': 'Kalavati G V',
            'title': 'Executive Director and Head of Development Centre, Siemens Healthineers',
            'bio_url': 'https://in.linkedin.com/in/kalavathig',
            
        },
        {
            'name': 'Manasi Datar',
            'title': 'Senior Specialist - Research and Technology, Siemens Healthineers',
            'bio_url': 'https://manasidatar.github.io/',
        },
        {
            'name': 'Prof. M Tanveer',
            'title': 'Professor, Department of Mathematics, Indian Institute of Technology Indore',
            'bio_url': 'https://mtanveer.profiles.iiti.ac.in/leader.php',
        },
        {
            'name': 'Dr. Uday Shivaji',
            'title': 'Senior Consultant - Medical Gastroenterologist, Mazumdar Shaw Medical Center',
            'bio_url': 'https://www.narayanahealth.org/doctors/dr-uday-nagesh-shivaji-gastroenterologist',
        },
        {
            'name': 'Sanjay Chaudhary',
            'title': 'Senior Vice President of R&D, Siemens Healthineers India',
            'bio_url': 'https://in.linkedin.com/in/sanjay-chaudhary-2205596',
        },
        {
            'name': 'Shwetanjali K',
            'title': 'CSR Head, Siemens Healthineers / Organizer',
            'bio_url': 'https://www.womenlifthealth.org/profile/shwetanjali-kumari/',
        },
        {
            'name': 'Vaanathi Sundaresan',
            'title': 'Assistant Professor, Indian Institute of Science (IISc) / Organizer',
            'bio_url': 'https://cds.iisc.ac.in/faculty/vaanathi/',
        }
    ]
}


SCHEDULE_DATA = {
    'day1': {
        'date': 'September 11, 2025',
        'title': 'Day 1: CDS, IISc (SERC Auditorium, IISc)',
        'sessions': [
            {'time': '09:30-10:00', 'event': 'Registration and Setting up posters'},
            {'time': '10:00-10:05', 'event': 'Welcome address'},
            {'time': '10:05-10:35', 'event': 'Keynote address', 'speaker': 'Kalavati G V, Executive Director and Head of Development Centre, Siemens Healthineers'},
            {'time': '10:35-11:15', 'event': 'Talk 1: AI for Precision Medicine: Used case from Oncology', 'speaker': 'Manasi Datar, Research Professional, Medical Image Analysis, Siemens Healthineers'},
            {'time': '11:15-11:45', 'event': 'Poster Session 1 / Tea break'},
            {'time': '11:45-12:30', 'event': 'Talk 2: Advancing the Diagnosis of Alzheimer\'s Disease: The Role of Shallow and Deep Learning Algorithms', 'speaker': 'Prof. M Tanveer, Professor, Indian Institute of Technology Indore'},
            {'time': '12:30-13:15', 'event': 'Talk 3: AI in Gastroenterology - current evidence, potential applications and ethical challenges', 'speaker': 'Dr. Uday Shivaji, Medical Gastroenterologist, Mazumdar Shaw Medical Center'},
            {'time': '13:15-14:30', 'event': 'Poster session & Lunch'},
            {'time': '14:30-16:00', 'event': 'Hands on session 1: MR Recon Open Recon and Open Apps (post processing)', 'speaker': 'Facilitators: Bhairav Mehta & Ravi Appaji'},
            {'time': '16:00-16:30', 'event': 'Poster Session 2 / Tea break / Networking'},
            {'time': '16:30-18:00', 'event': 'Hands on session 2: Intro to Machine learning techniques for medical image analysis – I', 'speaker': 'Facilitators: Pon Deepika & Raghavendra'}
        ]
    },
    'day2': {
        'date': 'September 12, 2025',
        'title': 'Day 2: CDS, IISc (SERC Auditorium, IISc)',
        'sessions': [
            {'time': '09:15-10:00', 'event': 'Registration and Setting up posters'},
            {'time': '10:00-11:00', 'event': 'Talk 1: Transforming healthcare with AI in precision medicine', 'speaker': 'Sanjay Chaudhary, Head, Digital & Automation, Siemens Healthineers'},
            {'time': '11:00-11:30', 'event': 'Poster session 3 / Tea break'},
            {'time': '11:30-13:15', 'event': 'Hands on session 3: Machine learning techniques for medical image analysis – II', 'speaker': 'Facilitators: Anudeep & Phillip'},
            {'time': '13:15-14:30', 'event': 'Poster session & Lunch Break'},
            {'time': '14:30-16:00', 'event': 'Hands on session 4: MONAI Labelling Intro + Intracranial Hemorrhage (ICH) Classification with MONAI Demo: BraTS 2018 3D Segmentation using MONAI\'s Model Zoo', 'speaker': 'Facilitators: Vaishnavi & Soumya'},
            {'time': '16:00-17:00', 'event': 'Siemens Healthineers CSR and IISc Collaboration Research Outcomes', 'speaker': 'Shwetanjali K and Vaanathi Sundaresan'},
            {'time': '17:00-17:30', 'event': 'Awards and Thank You Note'}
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

# IISc-Siemens Workshop Website

A modern, responsive website for the Advanced AI & Machine Learning Workshop organized by IISc and Siemens.

## Features

- **Home Page**: Workshop title, about section, speakers showcase, and scope
- **Schedule**: Detailed 2-day workshop schedule with sessions and speakers
- **Registration**: Registration information with Google Form integration
- **Selected Candidates**: List of selected participants loaded from CSV

## Project Structure

```
workshop-iisc-siemens/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── data/
│   └── selected_candidates.csv # CSV file with candidate data
├── templates/
│   ├── base.html              # Base template with navigation
│   ├── home.html              # Home page template
│   ├── schedule.html          # Schedule page template
│   ├── registration.html      # Registration page template
│   └── selected_candidates.html # Selected candidates page template
└── static/
    └── css/
        └── style.css          # Custom CSS styles
```

## Installation & Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **Access the website:**
   Open your browser and navigate to: `http://localhost:5000`

## Pages Overview

### Home Page (`/`)
- Workshop title and subtitle
- About section with workshop description
- Scope of the workshop with key topics
- Featured speakers with their expertise
- Statistics and call-to-action buttons

### Schedule (`/schedule`)
- Day-wise detailed schedule
- Session timings and speakers
- Venue information
- Important notes for participants

### Registration (`/registration`)
- Registration requirements and deadlines
- Fee structure for different categories
- Google Form integration (placeholder)
- Contact information

### Selected Candidates (`/selected-candidates`)
- Table view of all selected participants
- Status tracking (Confirmed/Pending)
- Summary statistics
- Filtering by category (Student/Faculty/Industry)

## Customization

### Adding New Candidates
Edit the `data/selected_candidates.csv` file with the following columns:
- name
- email
- institution
- category (Student/Faculty/Industry)
- research_area
- status (Confirmed/Pending)

### Updating Workshop Content
Modify the `WORKSHOP_DATA` and `SCHEDULE_DATA` dictionaries in `app.py`:

```python
WORKSHOP_DATA = {
    'title': 'Your Workshop Title',
    'subtitle': 'Your Workshop Subtitle',
    'about': 'Workshop description...',
    'scope': ['Topic 1', 'Topic 2', ...],
    'speakers': [...]
}
```

### Google Form Integration
Update the `form_url` in the registration route:
```python
form_url = "https://forms.google.com/your-actual-form-url"
```

## Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Icons**: Font Awesome 6
- **Data**: CSV file handling

## Responsive Design

The website is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones

## Browser Compatibility

Tested and compatible with:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## License

This project is created for educational purposes. Feel free to modify and use as needed.

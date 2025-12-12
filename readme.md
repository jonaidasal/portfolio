# Jonaid Asal - Portfolio Website

A modern, responsive portfolio website built with Flask, showcasing projects, skills, and professional information.

## Features

- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Modern UI**: Clean, professional design with smooth animations
- **Project Showcase**: Detailed presentation of key projects with features and tech stacks
- **Skills Section**: Visual representation of technical skills with progress bars
- **Smooth Navigation**: Single-page application with smooth scrolling
- **Mobile Menu**: Hamburger menu for mobile devices

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with CSS Grid and Flexbox
- **Fonts**: Google Fonts (Inter)
- **Deployment**: Render

## Local Development

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python app.py
   ```
4. Open your browser and navigate to `http://localhost:5000`

## Deployment on Render

### Step 1: Prepare Your Repository
1. Push all files to a GitHub repository
2. Make sure all files are committed:
   - `app.py`
   - `requirements.txt`
   - `templates/index.html`
   - `static/css/style.css`
   - `static/js/main.js`

### Step 2: Create Render Account
1. Go to [render.com](https://render.com)
2. Sign up or log in with your GitHub account

### Step 3: Create New Web Service
1. Click "New +" button
2. Select "Web Service"
3. Connect your GitHub repository
4. Configure the service:
   - **Name**: jonaid-portfolio (or your preferred name)
   - **Region**: Choose closest to your location
   - **Branch**: main (or your default branch)
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

### Step 4: Environment Settings
- **Environment**: Python 3
- **Instance Type**: Free (or your preferred plan)

### Step 5: Deploy
1. Click "Create Web Service"
2. Render will automatically deploy your application
3. Wait for the deployment to complete (usually 2-5 minutes)
4. Your site will be live at: `https://your-service-name.onrender.com`

## Project Structure

```
portfolio/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css     # Stylesheet
│   └── js/
│       └── main.js       # JavaScript functionality
└── README.md             # This file
```

## Customization

### Update Personal Information
Edit `app.py` to modify:
- Projects data
- Skills data
- Contact information

### Update Styling
Edit `static/css/style.css` to customize:
- Colors (CSS variables in `:root`)
- Fonts
- Layout
- Animations

### Update Content
Edit `templates/index.html` to modify:
- Section content
- Hero text
- About section

## Features in Detail

### Navigation
- Fixed navigation bar
- Smooth scrolling to sections
- Mobile-responsive hamburger menu
- Active link highlighting

### Hero Section
- Gradient background with pattern overlay
- Animated text appearance
- Call-to-action buttons

### Projects
- Card-based layout
- Category badges
- Feature lists
- Tech stack tags
- Hover effects

### Skills
- Progress bars with percentage
- Animated on scroll
- Detailed descriptions
- Professional layout

### Contact
- Contact information display
- Clean, accessible layout

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers

## Performance

- Lightweight design
- Optimized CSS and JavaScript
- Fast loading times
- Smooth animations

## License

© 2024 Jonaid Asal. All rights reserved.

## Contact

For questions or suggestions, feel free to reach out through the contact section on the website.
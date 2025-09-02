# Flask Analytics Website

A complete Flask-based website with built-in analytics tracking and dashboard functionality.

## Features

- **Multi-page website** with Home, About, Services, Contact, and Analytics pages
- **Custom Analytics System** with real-time tracking
- **Responsive Design** using Bootstrap 5
- **SQLite Database** for analytics data storage
- **Ready for Deployment** on multiple platforms

## Analytics Features

- 📊 **Real-time Page Views** - Track every page visit
- 📈 **Bounce Rate Analysis** - Monitor user engagement
- ⏱️ **Session Duration** - Average time spent on site
- 🔝 **Popular Pages** - Ranking of most visited content
- 📱 **User Behavior Tracking** - Session-based analytics

## Project Structure

```
flask-analytics-website/
├── app.py                 # Main Flask application
├── templates/             # Jinja2 templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Home page
│   ├── about.html        # About page
│   ├── services.html     # Services page
│   ├── contact.html      # Contact page
│   └── analytics.html    # Analytics dashboard
├── static/
│   └── style.css         # Custom CSS styles
├── requirements.txt      # Python dependencies
├── vercel.json          # Vercel deployment config
├── analytics.db         # SQLite database (auto-generated)
└── README.md           # This file
```

## Installation & Setup

### Local Development

1. **Clone or download** the project files
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application:**
   ```bash
   python app.py
   ```
4. **Open your browser** and visit `http://localhost:5000`

### Database Initialization

The SQLite database will be created automatically when you first run the application. The database includes:

- `page_views` table: Tracks individual page visits
- `sessions` table: Manages user sessions and behavior

## Deployment Options

### Option 1: Vercel (Recommended)
1. Install Vercel CLI: `npm i -g vercel`
2. Run: `vercel --prod`
3. Follow the prompts to deploy

**Note:** Vercel has limitations with SQLite for persistent storage. Consider using a cloud database for production.

### Option 2: Render
1. Create account at [render.com](https://render.com)
2. Connect your GitHub repository
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `gunicorn app:app`

### Option 3: PythonAnywhere
1. Upload files to your PythonAnywhere account
2. Set up a web app with Flask
3. Install requirements in a virtual environment
4. Configure the WSGI file to point to your app

### Option 4: Railway
1. Create account at [railway.app](https://railway.app)
2. Connect your GitHub repository
3. Railway will auto-detect Flask and deploy

## Google Analytics Integration

To integrate Google Analytics 4 (GA4):

1. **Get your GA4 Measurement ID** from Google Analytics
2. **Edit `templates/base.html`**:
   - Uncomment the Google Analytics section
   - Replace `GA_MEASUREMENT_ID` with your actual ID
3. **Redeploy** your application

```html
<!-- Replace this in base.html -->
<script async src="https://www.googletagmanager.com/gtag/js?id=YOUR_GA4_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'YOUR_GA4_ID');
</script>
```

## Custom Analytics API

The application includes a REST API endpoint for analytics data:

```
GET /api/analytics
```

Returns JSON with:
- Total page views
- Bounce rate percentage
- Average session duration
- Most popular pages

## Customization

### Adding New Pages
1. Create a new template in `templates/`
2. Add a route in `app.py`
3. Update navigation in `templates/base.html`
4. Add analytics tracking with `track_page_view()`

### Styling
- Modify `static/style.css` for custom styles
- Bootstrap 5 classes are available throughout
- CSS custom properties for easy color theming

### Database Schema
Current tables:
- `page_views`: id, session_id, page, user_agent, ip_address, timestamp
- `sessions`: id, session_id, start_time, last_activity, page_count

## Security Considerations

For production deployment:
1. **Change the secret key** in `app.py`
2. **Use environment variables** for sensitive data
3. **Implement HTTPS** (most hosting platforms provide this)
4. **Consider rate limiting** for the analytics endpoints
5. **Validate user input** in contact forms

## Performance Tips

1. **Database optimization**: Add indexes for frequently queried columns
2. **Caching**: Implement Flask-Caching for analytics data
3. **CDN**: Use a CDN for static assets
4. **Monitoring**: Add application monitoring (New Relic, DataDog)

## Troubleshooting

### Common Issues

1. **Database locked error**: Ensure only one Flask instance is running
2. **Template not found**: Check file paths and template directory
3. **CSS not loading**: Verify static file paths and Flask static_folder config
4. **Analytics not working**: Check browser console for JavaScript errors

### Development Mode
```bash
export FLASK_ENV=development
python app.py
```

## License

This project is open source and available under the MIT License.

## Support

For questions or issues:
- Check the analytics dashboard for tracking verification
- Review browser developer console for errors
- Ensure all dependencies are installed correctly

## Features Checklist

- ✅ Multi-page Flask website (Home, About, Services, Contact)
- ✅ Navigation bar across all pages
- ✅ Custom analytics system with SQLite database
- ✅ Analytics dashboard with key metrics
- ✅ Responsive Bootstrap 5 design
- ✅ Production-ready deployment configuration
- ✅ Google Analytics integration ready
- ✅ Clean, commented, well-structured code
- ✅ Requirements.txt with all dependencies
- ✅ Multiple deployment options (Vercel, Render, etc.)

---

**This site is analytics-enabled** and ready for production deployment!

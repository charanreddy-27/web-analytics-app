# Flask Analytics Website Deployment Guide

## Quick Start

1. **Local Development:**
   ```bash
   pip install -r requirements.txt
   python app.py
   ```
   Visit: http://localhost:5000

2. **Production Deployment:**
   ```bash
   gunicorn app:app
   ```

## Deployment Platforms

### Vercel (Free Tier)
```bash
npm i -g vercel
vercel --prod
```

### Render (Free Tier)
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`

### Railway (Free Tier)
- Auto-detects Flask
- Zero configuration deployment

### PythonAnywhere (Free Tier)
- Upload files
- Set WSGI file to `app`
- Install requirements in console

## Environment Variables

For production, set these environment variables:
- `FLASK_ENV=production`
- `SECRET_KEY=your-secret-key-here`

## Database

- SQLite for development
- Consider PostgreSQL for production
- Database auto-initializes on first run

## Features

✅ Analytics Dashboard  
✅ Responsive Design  
✅ Multi-page Navigation  
✅ Contact Form  
✅ Real-time Metrics  
✅ Production Ready

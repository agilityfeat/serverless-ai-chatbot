# Frontend Setup

## Quick Start

1. **Deploy the backend first:**
   ```bash
   cd ..
   sam build
   sam deploy --guided
   ```

2. **Get your API endpoint** from the deployment output (look for `ChatApiUrl`)

3. **Update the API endpoint** in `script.js`:
   - Open `script.js`
   - Replace `YOUR_API_ENDPOINT_HERE` with your actual API Gateway URL

4. **Serve the frontend locally:**
   ```bash
   python -m http.server 8000
   ```
   
5. **Open in browser:** http://localhost:8000

## Production Deployment

For production, you can:
- Host on AWS S3 + CloudFront
- Deploy to Netlify/Vercel
- Use any static hosting service

## Features

- Modern, responsive chat interface
- Real-time messaging with loading states
- Error handling and user feedback
- Mobile-friendly design
- Automatic conversation history (handled by backend)
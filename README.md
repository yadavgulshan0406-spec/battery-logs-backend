# Battery Logs Backend

This is a Flask backend to fetch battery data securely from Lectrix API.

## 🚀 Setup

1. Clone repo
   ```bash
   git clone https://github.com/yourusername/battery-logs-backend.git
   cd battery-logs-backend
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run locally
   ```bash
   export API_TOKEN=your-secret-token
   python app.py
   ```

4. Deploy on **Render**
   - Add `API_TOKEN` in Render Environment Variables
   - Start command:
     ```bash
     gunicorn app:app
     ```

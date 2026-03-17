# ElderCare AI — Setup & Configuration Guide

## 🔑 Getting Your Gemini API Key

ElderCare AI uses **Gemini 1.5 Flash** for answer generation. The free tier provides:
- **15 requests per minute (RPM)** — well within expected usage
- **1 million token context window** — plenty for RAG
- **No credit card required** for the free tier

### Step-by-Step: Get Your API Key

1. **Go to Google AI Studio:**
   - Visit: https://makersuite.google.com/app/apikeys

2. **Sign in with your Google account**
   - Create a new Google account if needed (free)

3. **Create an API Key:**
   - Click "Create API Key"
   - Select "Create API key in new project"
   - Your API key will be displayed (looks like: `AIza...`)

4. **Copy the key and add to `.env`:**
   ```bash
   GEMINI_API_KEY=AIza_your_key_here
   ```

5. **Enable the API (if needed):**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Enable "Google Generative Language API"

### ⚠️ Important: Protect Your API Key

**NEVER share or commit your API key to public repositories!**

```bash
# .gitignore should already include:
.env
.env.local
*.key
```

If you accidentally expose your key, regenerate it immediately in AI Studio.

---

## 🏃 Running the Application

### Windows Users

```powershell
# Activate virtual environment
.venv\Scripts\Activate.ps1

# Run the app
python app.py
```

### macOS / Linux Users

```bash
# Activate virtual environment
source .venv/bin/activate

# Run the app
python app.py
```

### Check if it's running

Open your browser and go to:
```
http://127.0.0.1:7860
```

You should see the ElderCare AI interface!

---

## 📁 Adding Knowledge Base Documents

### Step 1: Create Document Files

Create `.txt` files in the `data/` directory:

**Example: data/PMVVY_scheme.txt**
```
# PMVVY - Pradhan Mantri Vaya Vandana Yojana

This is a pension scheme for senior citizens in India.

## Who Can Apply?
- Age 60 years or above
- Indian citizen
- No income limit

## What Are the Benefits?
- Guaranteed pension for 10 years
- 8% return per annum (yearly)
- Can be taken at bank or post office

## How to Apply?
1. Visit nearest post office or bank
2. Submit KYC documents (Aadhaar, PAN)
3. Complete application form
4. Investment: Minimum ₹1,50,000

## Contact Information
- Post Office Helpline: 1800-180-1111
- Website: indiapost.gov.in
```

### Step 2: Supported Formats

- **Text files (`.txt`)** — Plain text, UTF-8 encoding
- **PDF files (`.pdf`)** — Scanned documents, text extraction

### Step 3: Save and Restart

```bash
# 1. Save files to data/ directory
# 2. Restart the application
python app.py
# 3. You'll see in terminal: "Initializing ChromaDB with X chunks..."
```

The app automatically loads and chunks all documents on startup.

---

## 🔍 Testing the System

### Test 1: Basic Question (Text)

1. Go to the "💬 Keyboard" tab
2. Type: "What is the PMVVY scheme?"
3. Click "Send"
4. Verify you get an answer with sources

### Test 2: Follow-up Question

1. Type: "Tell me more about the benefits"
2. The system should resolve "the benefits" → "PMVVY benefits" using chat history
3. Check that the answer is relevant

### Test 3: Voice Input

1. Go to the "🎙️ Voice Input" tab
2. Click the microphone icon
3. Speak clearly: "What medications help with high blood pressure?"
4. Wait for transcription and response
5. Verify the audio response plays

### Test 4: Emergency Response

1. Type or say: "emergency help" or "chest pain"
2. Verify you immediately get emergency numbers:
   - Ambulance: 108
   - Police: 100
   - Health Helpline: 104
   - Senior Citizen Helpline: 14567

### Test 5: Clear Conversation

1. Have a conversation with 2-3 exchanges
2. Click "🔄 Clear Conversation"
3. Verify chat is empty
4. Type a new question
5. Verify the system doesn't reference old conversation

---

## 📊 Monitoring & Troubleshooting

### If the app won't start:

**Error: `ModuleNotFoundError: No module named 'langchain'`**
```bash
# Solution: Install requirements
pip install -r requirements.txt
```

**Error: `GEMINI_API_KEY not found`**
```bash
# Solution: Create .env file
cp .env.example .env
# Edit .env and add your API key
```

**Error: `Connection to Google API failed`**
```bash
# Likely causes:
# 1. API key is invalid
# 2. Internet connection issue
# 3. API rate limit (15 RPM) exceeded
# Wait a few minutes and try again
```

**Error: `Microphone not found`**
```bash
# This is normal if device has no microphone
# Use the text input instead (💬 Keyboard tab)
```

### Check the logs:

The app prints detailed logs to the terminal. Look for:
- `RAG Engine Initialization Complete.` ✅ Database loaded
- `Initializing ChromaDB with X chunks...` ✅ Vector store created
- `Error: ...` ❌ Something went wrong

---

## 🎯 Performance Tips

### Faster Responses

1. **Increase the timeout:**
   - Responses default to ~5 seconds
   - Gradio may show "Loading..." briefly — this is normal

2. **Use specific questions:**
   - ✅ "What is PMVVY pension amount?" (specific)
   - ❌ "Tell me everything about pensions" (vague)

3. **Clear conversation periodically:**
   - Long chat histories slow down queries slightly
   - Clear after 10+ exchanges

### Better Voice Recognition

1. **Speak slowly and clearly**
2. **Minimize background noise**
3. **Use `en-IN` locale** — system auto-detects Indian English
4. **If STT fails, switch to text input** (💬 Keyboard tab)

---

## 🔐 Privacy & Security

**Important for elderly users and caregivers:**

- ✅ **No user data stored** — Conversations are session-only
- ✅ **No persistent profiles** — Each session is fresh
- ✅ **Local knowledge base** — Documents stay on your device
- ⚠️ **API calls to Gemini** — Queries are sent to Google (encrypted)

**For sensitive healthcare information:**
- Don't share personal medical history
- Speak in general terms (e.g., "medication for high blood pressure" not specific patient names)

---

## 📞 Getting Help

### Common Questions

**Q: Can I use this offline?**  
A: No, it requires internet for Gemini API and Google STT. We're planning offline support for v2.0.

**Q: How often should I update the knowledge base?**  
A: Government schemes change occasionally. Update documents when you receive official notices (yearly recommended).

**Q: Can family members add documents?**  
A: Yes! Anyone with access can add `.txt` files to the `data/` folder.

**Q: Is it really free?**  
A: Yes! Gemini has a **free tier with 15 RPM limit**. That's 15 queries per minute — plenty for typical usage.

### Report a Bug

If something's broken:
1. Note the exact error message in the terminal
2. Copy the `.env` file content (remove API key)
3. Describe what you were trying to do
4. Email support with these details

---

## 📚 Additional Resources

- **LangChain Documentation:** https://python.langchain.com/
- **ChromaDB Guide:** https://docs.trychroma.com/
- **Gemini API Docs:** https://ai.google.dev/docs
- **Gradio Tutorial:** https://gradio.app/guides/

---

**Need Help?** Reach out to the community or file an issue on GitHub.

_ElderCare AI v1.0 — March 2026_

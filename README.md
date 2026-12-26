# Medical Microbiology & Pharmacology Streamlit Revision Web Application

This interactive web application is designed for medical students to revise both **Conceptual Questions** and **Multiple-Choice Questions (MCQs)** across Medical Bacteriology, Immunology, and Antimicrobial Pharmacology.

## 🌟 Key Features
- **Flexible Revision Modes**: Choose between Conceptual Questions, MCQs, or Combined Mixed Practice.
- **Subject Filtering**: Easily switch between Bacteriology, Immunology, and Pharmacology.
- **Automatic Progress Saving**: Uses browser `localStorage` and `st.session_state` to automatically save completed questions, score, and accuracy across sessions without needing JSON uploads/downloads.
- **Minimalist & Clean UI**: Custom styled with soft cyan (`#0891b2`), crisp white background (`#f8fafc`), and dark Montserrat typography for high readability.
- **Responsive Mobile & Desktop Design**: Looks and works great on phones, tablets, and laptops.

---

## 🚀 How to Host on Streamlit Cloud via GitHub

### Step 1: Create a GitHub Repository
1. Log in to [GitHub](https://github.com).
2. Click **New Repository**.
3. Name your repository (e.g., `medmicro-pharm-revision`).
4. Keep it **Public** (required for free Streamlit Cloud hosting) and click **Create repository**.

### Step 2: Upload Project Files
Upload the following files to your new GitHub repository:
- `app.py` (Main Streamlit script)
- `requirements.txt` (Dependencies file)
- `.streamlit/config.toml` (Theme configuration file)

### Step 3: Deploy to Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io) and log in with your GitHub account.
2. Click **New app**.
3. Select your repository (`medmicro-pharm-revision`), branch (`main`), and set Main file path to `app.py`.
4. Click **Deploy!**

Your web application will be live in ~1-2 minutes with a shareable URL for you and your classmates!

# 🚀 Flask-Discord Webhook Integrator

A lightweight Python web application built with Flask that bridges user input to a Discord server via webhooks, while maintaining a local message archive.

## ✨ Features

* **💬 Direct Discord Integration:** Easily send text messages from the web interface directly to a designated Discord channel.
* **🗄️ Local Database Archiving:** Automatically logs and stores all sent messages in a lightweight SQLite database.
* **🌐 Clean Web Interface:** A simple, user-friendly frontend (`index.html`) for submitting new messages and viewing recent message history directly from the database.

## 🛠️ Technologies Built With

* **Backend:** Python 3, Flask
* **Database:** SQLite
* **Frontend:** HTML5, Jinja2 Templates
* **Integration:** Discord Webhooks API

## 📂 Project Structure

\`\`\`text
├── app.py               # Main Flask application and routing
├── database.db          # SQLite database (generated automatically)
├── templates/
│   └── index.html       # Web interface for input and display
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
\`\`\`

## 🚀 Getting Started

Follow these steps to get a local copy up and running.

### Prerequisites

* Python 3.x installed on your machine.
* A Discord server where you have permission to create Webhooks.

### Installation

1. **Clone the repository:**
   \`\`\`bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   cd YOUR_REPO_NAME
   \`\`\`

2. **Create a virtual environment (Recommended):**
   \`\`\`bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   \`\`\`

3. **Install the dependencies:**
   \`\`\`bash
   pip install flask requests
   \`\`\`

4. **Configure the Webhook:**
   * Open `app.py`.
   * Locate the Discord webhook URL variable and replace it with your actual Discord Webhook URL.

### Running the Application

1. Start the Flask development server:
   \`\`\`bash
   python app.py
   \`\`\`
2. Open your web browser and navigate to: `http://127.0.0.1:5000`

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).

# Twitter/X Data Crawler - Windows Desktop Application

This is a Windows desktop application that allows you to crawl Twitter/X data using tweet-harvest, converted from the original Google Colab notebook.

## Features

- GUI interface for easy input of crawling parameters
- Secure token input (hidden from view)
- Progress tracking during crawling
- Data preview functionality
- Automatic data cleaning and anonymization
- CSV export with customizable filename

## Requirements

- Windows 7 or later
- Node.js (v14 or higher recommended)
- Python 3.7 or higher

## Installation

### Method 1: Direct Setup (Recommended)

1. Install Python 3.7+ from https://www.python.org/
2. Install Node.js from https://nodejs.org/
3. Download all files from this repository to a folder
4. Open Command Prompt in the folder and run:
   ```
   python setup_deps.py
   ```
5. Double-click `run_app.bat` or run:
   ```
   python twitter_crawler_app.py
   ```

### Method 2: Using Pre-built Executable

If an executable is provided:
1. Download the installer/ZIP file
2. Run the installer or extract the ZIP
3. Launch the application from the Start menu or desktop shortcut

## How to Use

1. **Get Your Auth Token**:
   - Login to Twitter/X in your browser
   - Open Developer Tools (F12)
   - Go to Application tab > Cookies > twitter.com
   - Find the "auth_token" cookie value

2. **Enter Parameters**:
   - Auth Token: Paste your token (will be hidden)
   - Search Keyword: Your Twitter search query
     - Example: `piala dunia u-20 lang:id since:2023-03-01 until:2023-03-28`
     - For exact phrase: `"climate change"`
     - For hashtags: `#python OR #javascript`
   - Tweet Limit: Number of tweets to crawl (1-2000)
   - Output Directory: Where to save the CSV file

3. **Options**:
   - Check "Anonymize usernames" to protect user privacy in research

4. **Start Crawling**:
   - Click "Start Crawling" button
   - Monitor progress in the status bar
   - View sample of crawled data in preview area

## Creating Executable (For Distributing)

To package the application as a Windows executable:

1. Install build requirements:
   ```
   pip install -r requirements_build.txt
   ```

2. Run the build script:
   ```
   python build_app.py
   ```

This will create:
- A `dist` folder with the executable
- An Inno Setup script (`twitter_crawler_installer.iss`) to create an installer

## Technical Notes

- The application installs tweet-harvest locally in a `temp_node_modules` directory
- Dependencies are checked at startup to ensure all required components are available
- The application uses absolute paths to ensure compatibility when changing directories during execution

## Troubleshooting

- **Node.js not found**: Make sure Node.js is installed and added to PATH
- **Tweet-harvest error**: Check that your auth token is valid and still active
- **Rate limiting**: If you get rate limit errors, reduce the number of tweets or increase delay time

## Important Notes

- This tool is intended for academic and non-commercial use
- Respect Twitter's Terms of Service
- Don't publish or share tokens or personal data
- Always cite data sources in academic work
- Be mindful of privacy when using data for research

## Disclaimer

This application is provided as-is without warranty. The author is not responsible for any issues arising from its use. Please ensure compliance with all applicable laws and terms of service.
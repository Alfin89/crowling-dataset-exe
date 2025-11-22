import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import subprocess
import sys
import os
import re
import pandas as pd
from tabulate import tabulate
import threading
import time
import platform

class TwitterCrawlerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Twitter/X Data Crawler - Desktop Edition")
        self.root.geometry("700x500")
        
        # Configure styles
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Check dependencies on startup
        if not self.check_dependencies():
            messagebox.showerror("Dependencies Error", 
                "Required dependencies are missing. Please run setup_deps.py first.\n\n" +
                "1. Install Node.js from https://nodejs.org/\n" +
                "2. Run 'python setup_deps.py'\n" +
                "3. Then restart this application.")
            sys.exit(1)
        
        self.setup_gui()
    
    def check_dependencies(self):
        """Check if required dependencies are available"""
        # Check Node.js
        try:
            result = subprocess.run(['node', '--version'], capture_output=True, text=True, timeout=10)
            if result.returncode != 0:
                return False
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
        
        # Check if tweet-harvest is available locally
        tweet_harvest_exists = os.path.exists('temp_node_modules/node_modules/tweet-harvest')
        if not tweet_harvest_exists:
            return False
        
        # Try importing required Python packages
        try:
            import pandas
            import tabulate
        except ImportError:
            return False
        
        return True
    
    def setup_gui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="Twitter/X Data Crawler", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Auth Token
        ttk.Label(main_frame, text="Auth Token:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.auth_token_var = tk.StringVar()
        self.auth_token_entry = ttk.Entry(main_frame, textvariable=self.auth_token_var, show="*", width=50)
        self.auth_token_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Search Keyword
        ttk.Label(main_frame, text="Search Keyword:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.search_keyword_var = tk.StringVar(value="piala dunia u-20 until:2023-03-28 since:2023-03-01")
        self.search_keyword_entry = ttk.Entry(main_frame, textvariable=self.search_keyword_var, width=50)
        self.search_keyword_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Tweet Limit
        ttk.Label(main_frame, text="Tweet Limit:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.limit_var = tk.StringVar(value="50")
        self.limit_entry = ttk.Entry(main_frame, textvariable=self.limit_var, width=10)
        self.limit_entry.grid(row=3, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Output Directory
        ttk.Label(main_frame, text="Output Directory:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.output_dir_var = tk.StringVar(value=os.getcwd())
        self.output_dir_entry = ttk.Entry(main_frame, textvariable=self.output_dir_var, width=40)
        self.output_dir_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        self.browse_button = ttk.Button(main_frame, text="Browse", command=self.browse_directory)
        self.browse_button.grid(row=4, column=1, sticky=tk.E, pady=5)
        
        # Anonymize usernames option
        self.anonymize_var = tk.BooleanVar(value=True)
        self.anonymize_check = ttk.Checkbutton(main_frame, text="Anonymize usernames", variable=self.anonymize_var)
        self.anonymize_check.grid(row=5, column=0, columnspan=2, sticky=tk.W, pady=10)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=20)
        
        # Status label
        self.status_var = tk.StringVar(value="Ready to start crawling")
        self.status_label = ttk.Label(main_frame, textvariable=self.status_var)
        self.status_label.grid(row=7, column=0, columnspan=2, pady=5)
        
        # Start button
        self.start_button = ttk.Button(main_frame, text="Start Crawling", command=self.start_crawling)
        self.start_button.grid(row=8, column=0, columnspan=2, pady=20)
        
        # Preview text area
        ttk.Label(main_frame, text="Preview:").grid(row=9, column=0, sticky=tk.W, pady=(10, 5))
        self.preview_text = tk.Text(main_frame, height=10, width=80)
        self.preview_text.grid(row=10, column=0, columnspan=2, pady=5)
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
    
    def browse_directory(self):
        directory = filedialog.askdirectory()
        if directory:
            self.output_dir_var.set(directory)
    
    def start_crawling(self):
        # Validate inputs
        if not self.auth_token_var.get().strip():
            messagebox.showerror("Error", "Auth token is required")
            return
        
        if not self.search_keyword_var.get().strip():
            messagebox.showerror("Error", "Search keyword is required")
            return
        
        try:
            limit = int(self.limit_var.get())
            if limit <= 0 or limit > 2000:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Tweet limit must be a number between 1 and 2000")
            return
        
        # Disable UI during crawling
        self.start_button.config(state='disabled')
        self.status_var.set("Starting crawling process...")
        self.progress.start()
        
        # Start crawling in a separate thread
        threading.Thread(target=self.crawl_tweets, daemon=True).start()
    
    def crawl_tweets(self):
        try:
            # Get parameters
            auth_token = self.auth_token_var.get().strip()
            search_keyword = self.search_keyword_var.get().strip()
            limit = int(self.limit_var.get())
            output_dir = self.output_dir_var.get()
            
            # Generate safe filename
            safe_name = re.sub(r'[^a-zA-Z0-9_-]', '_', search_keyword[:30]).lower()
            filename = f"{safe_name}_{limit}.csv"
            full_path = os.path.join(output_dir, filename)
            
            # Update status
            self.update_status(f"Running tweet-harvest for '{search_keyword}'...")
            
            # Prepare the command
            # Use the locally installed tweet-harvest
            # Get the absolute path to ensure it works from any directory
            tweet_harvest_path = os.path.abspath(os.path.join('temp_node_modules', 'node_modules', 'tweet-harvest', 'dist', 'bin.js'))
            cmd = [
                'node', 
                tweet_harvest_path,
                '-o', filename,
                '-s', search_keyword,
                '-l', str(limit),
                '--token', auth_token,
                '--delay', '2500'  # delay 2.5 detik
            ]
            
            # Run the command in the output directory to ensure proper file creation
            original_cwd = os.getcwd()
            os.chdir(output_dir)
            try:
                result = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    timeout=600  # timeout 10 menit
                )
            finally:
                os.chdir(original_cwd)
            
            # Sensor token in error output
            stderr_clean = result.stderr.replace(auth_token, "[REDACTED]")
            
            if result.returncode != 0:
                raise Exception(f"Error running tweet-harvest: {stderr_clean}")
            
            # Process the data
            self.update_status("Processing crawled data...")
            tweets_data_dir = os.path.join(output_dir, "tweets-data")
            output_path = os.path.join(tweets_data_dir, filename)
            
            # Create tweets-data directory if it doesn't exist
            os.makedirs(tweets_data_dir, exist_ok=True)
            
            if not os.path.exists(output_path):
                raise Exception(f"Output file not found: {output_path}")
            
            # Load and clean data
            df = pd.read_csv(output_path, delimiter=";", on_bad_lines='skip', low_memory=False)
            
            # Select important columns
            col_order = [
                'date', 'text', 'user.username', 'retweetCount',
                'likeCount', 'quoteCount', 'replyCount', 'url'
            ]
            available_cols = [c for c in col_order if c in df.columns]
            df_clean = df[available_cols].copy()
            
            # Anonymize usernames if requested
            if self.anonymize_var.get() and 'user.username' in df_clean.columns:
                df_clean['user.username'] = 'user_' + (pd.util.hash_pandas_object(df_clean['user.username']) % 10000).astype(str)
            
            # Save cleaned data
            clean_filename = f"clean_{filename}"
            clean_path = os.path.join(output_dir, clean_filename)
            df_clean.to_csv(clean_path, index=False)
            
            # Update UI with preview
            preview_data = df_clean.head()
            preview_str = tabulate(
                preview_data,
                headers='keys',
                tablefmt='simple_outline',
                showindex=False,
                maxcolwidths=[12, 40, 12, 5, 5, 5, 5, 20]
            )
            
            # Update UI in main thread
            self.root.after(0, self.update_ui_success, len(df), clean_path, preview_str)
            
        except Exception as e:
            self.root.after(0, self.update_ui_error, str(e))
    
    def update_status(self, message):
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def update_ui_success(self, tweet_count, clean_path, preview_str):
        self.progress.stop()
        self.start_button.config(state='normal')
        self.status_var.set(f"Success! {tweet_count} tweets saved to: {clean_path}")
        
        # Clear and update preview
        self.preview_text.delete(1.0, tk.END)
        self.preview_text.insert(tk.END, preview_str)
    
    def update_ui_error(self, error_message):
        self.progress.stop()
        self.start_button.config(state='normal')
        self.status_var.set("Error occurred during crawling")
        messagebox.showerror("Error", error_message)


if __name__ == "__main__":
    root = tk.Tk()
    app = TwitterCrawlerApp(root)
    root.mainloop()
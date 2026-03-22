import os
from dotenv import load_dotenv
import schedule
import time
from datetime import datetime
from fetch_news import get_latest_ai_news
from ai_processor import summarize_and_predict
from emailer import send_email

def job():
    print(f"\n{'='*50}")
    print(f"Starting AI News Digest Job at {datetime.now()}")
    print(f"{'='*50}")
    
    try:
        # Step 1: Fetch
        articles = get_latest_ai_news(limit=10)
        
        if not articles:
            print("No news found. Skipping job.")
            return

        # Step 2: AI Process
        html_content = summarize_and_predict(articles)
        
        # Step 3: Send Email
        send_email(html_content)
        
        print(f"[{datetime.now()}] Job completed successfully.\n")
    except Exception as e:
        print(f"[{datetime.now()}] An error occurred during job execution: {e}")

if __name__ == "__main__":
    # Load env variables if running locally without Docker
    load_dotenv()
    
    print("AI News Mailer Started.")
    
    # Check if this is meant to be a single run or a scheduled daemon
    RUN_MODE = os.getenv("RUN_MODE", "ONCE").upper()
    
    if RUN_MODE == "ONCE":
        print("RUN_MODE is set to ONCE. Running job immediately...\n")
        job()
    else:
        # e.g., RUN_MODE=DAILY, RUN_TIME=08:00
        run_time = os.getenv("RUN_TIME", "08:00")
        print(f"RUN_MODE is scheduled. Job will run every day at {run_time}.\n")
        
        schedule.every().day.at(run_time).do(job)
        
        # Run immediately on boot as well
        print("Running initial boot execution...")
        job()
        
        print("Entering scheduler loop. Waiting for next execution...")
        while True:
            schedule.run_pending()
            time.sleep(60)

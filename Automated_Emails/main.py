import pandas
from news import NewsFeed
import datetime

# We removed 'import yagmail' because we are simulating the email now!

def send_email_simulation():
    today = datetime.datetime.now()
    
    # Get news from yesterday to today
    news_feed = NewsFeed(interest=row['interest'],
                         from_date=(today - datetime.timedelta(days=1)).strftime("%Y-%m-%d"),
                         to_date=today.strftime("%Y-%m-%d"))
    
    # --- MODIFICATION: Simulation Mode ---
    # Instead of crashing with a bad password, we print the email to the terminal.
    print(f"\n----------------------------------------------------")
    print(f" [SIMULATION] Sending email to: {row['email']}")
    print(f" SUBJECT: Your {row['interest']} news for today!")
    print(f" BODY: Hi {row['name']}, See what's on about {row['interest']} today.")
    print(f" CONTENT START:\n{news_feed.get()}")
    print(f"----------------------------------------------------\n")

# --- MAIN EXECUTION ---
print("Reading Excel file...")
df = pandas.read_excel("people.xlsx")

for index, row in df.iterrows():
    send_email_simulation()

print("All emails simulated successfully!")
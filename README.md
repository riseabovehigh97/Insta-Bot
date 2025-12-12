 Instagram Automation Bot (Python + Selenium)

A modular Instagram automation tool built using Python,
Selenium, and helper utility scripts.
The bot can scrape users, follow/unfollow accounts, interact with posts,
send DMs, and analyze non-followers --- each feature separated into its
own script.

 Features

 User Management

-   Scrape followers & following lists
-   Detect non-followers
-   Auto-follow users
-   Auto-unfollow users who don't follow back

 Engagement Automation

-   Send direct messages
-   Like hashtag posts
-   Comment on hashtag posts
-   Follow users from posts
-   Extract post links and metadata

 Modular Structure

Each action is handled by a separate Python script: - Easy to maintain -
Easy to customize - Easy to run individually

 Project Structure

    Bot/
    │
    ├── __pycache__/
    ├── config/
    │   └── credentials.py
    ├── utility_methods/
    ├── chromedriver
    ├── chromedriver_win32.zip
    ├── bot.py
    ├── Followers.py
    ├── FollowSelenium.py
    ├── NonFollowers.py
    ├── getsurfollowing.py
    ├── Likes.py
    ├── DM.py
    ├── Post.py
    ├── New.py
    ├── Test.py
    ├── links.xlsx

 Installation

 1. Clone the repository

    git clone https://github.com/yourusername/instabot.git
    cd instabot/Bot

 2. Install required packages

    pip install -r requirements.txt

 3. Add your credentials

Edit:

    config/credentials.py

Example:

``` python
USERNAME = "your_instagram_username"
PASSWORD = "your_password"
```

 4. Download ChromeDriver

Make sure ChromeDriver matches your Chrome version.
Place it inside:

    Bot/chromedriver

 Usage

 Scrape followers

    python Followers.py

 Scrape following

    python getsurfollowing.py

 Find non-followers

    python NonFollowers.py

 Auto-follow users

    python FollowSelenium.py

 Send automated DMs

    python DM.py

 Like or comment on hashtag posts

    python Likes.py
    python Post.py

 Safety Notes

Instagram has automation limits. To avoid shadowbans:

-   Do NOT follow/unfollow too fast
-   Add delays between actions
-   Avoid running 24/7
-   Do not spam DMs or comments
-   Prefer random wait times (2--8 seconds)

Use responsibly. This project is for educational purposes only.

 License

This project is provided for learning and automation testing only.
Using automation on real Instagram accounts may violate Instagram's
Terms.

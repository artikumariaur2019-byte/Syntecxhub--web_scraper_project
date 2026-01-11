import time
import urllib.robotparser as robotparser

def can_scrape(url, user_agent="*"):
    rp = robotparser.RobotFileParser()
    rp.set_url(url + "/robots.txt")
    rp.read()
    return rp.can_fetch(user_agent, url)

def apply_delay(seconds):
    time.sleep(seconds)

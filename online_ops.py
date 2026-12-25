import requests
import wikipedia
import pywhatkit as kit
from email.message import EmailMessage
import smtplib
from decouple import config

def find_my_ip():
    ip_address = requests.get('https://api64.ipify.org?format=json').json()
    return ip_address["ip"]

def search_on_wikipedia(query):
    results = wikipedia.summary(query, sentences=2)
    return results

def play_on_youtube(video):
    kit.playonyt(video)

def search_on_google(query):
    kit.search(query)

def get_latest_news():
    api_key = config("NEWS_API_KEY", default=None)
    if not api_key:
        return ["Add NEWS_API_KEY to .env to enable news."]

    news_headlines = []
    res = requests.get(
        f"https://newsapi.org/v2/top-headlines",
        params={"country": "in", "apiKey": api_key, "category": "general"},
        timeout=10,
    )
    res.raise_for_status()
    articles = res.json().get("articles", [])
    for article in articles:
        news_headlines.append(article["title"])
    return news_headlines[:5]

def get_weather_report(city):
    app_id = config("OPENWEATHER_APP_ID", default=None)
    if not app_id:
        raise RuntimeError("OPENWEATHER_APP_ID must be set in .env.")

    res = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        params={"q": city, "appid": app_id, "units": "metric"},
        timeout=10,
    )
    res.raise_for_status()
    data = res.json()
    weather = data["weather"][0]["main"]
    temperature = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    return weather, f"{temperature}℃", f"{feels_like}℃"

def get_random_joke():
    headers = {
        'Accept': 'application/json'
    }
    res = requests.get("https://icanhazdadjoke.com/", headers=headers).json()
    return res["joke"]

def get_random_advice():
    res = requests.get("https://api.adviceslip.com/advice").json()
    return res['slip']['advice']


def get_trending_movies():
    api_key = config("TMDB_API_KEY", default=None)
    if not api_key:
        return ["Add TMDB_API_KEY to .env to enable trending movies."]

    res = requests.get(
        "https://api.themoviedb.org/3/trending/movie/day",
        params={"api_key": api_key},
        timeout=10,
    )
    res.raise_for_status()
    movies = res.json().get("results", [])
    return [movie["title"] for movie in movies[:5]]


def send_whatsapp_message(number, message):
    kit.sendwhatmsg_instantly(number, message, wait_time=15, tab_close=True)


def send_email(receiver_address, subject, message):
    sender_address = config("EMAIL_ADDRESS", default=None)
    sender_password = config("EMAIL_PASSWORD", default=None)
    if not sender_address or not sender_password:
        raise RuntimeError("EMAIL_ADDRESS and EMAIL_PASSWORD must be set in .env.")

    email = EmailMessage()
    email["From"] = sender_address
    email["To"] = receiver_address
    email["Subject"] = subject
    email.set_content(message)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_address, sender_password)
        smtp.send_message(email)
    return True
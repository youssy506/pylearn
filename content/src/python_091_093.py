from dsl import lesson, C, X, S, M, G, Q, Card, T, E
from python_080_084 import QT_NOTE

# ---------------------------------------------------------------- 091
lesson(
    91,
    summary="""
        A weather app that fetches real-time data from the OpenWeatherMap API (openweathermap.org; a free account
        gives you an API key, which may take a few minutes to become active). Imports: sys, requests, from
        QtWidgets QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, and Qt from QtCore. class
        WeatherApp(QWidget) creates a city label ("Enter city name: "), a line edit, a "Get Weather" button and
        labels for the temperature, an emoji and a description; initUI sets the title, a QVBoxLayout, centre
        alignment, object names and one style sheet with #id selectors (city label 40px italic, temperature 75px,
        emoji 100px in the "Segoe UI emoji" font, description 50px). The button's clicked signal calls
        get_weather: build `url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"`,
        `response = requests.get(url)`, `response.raise_for_status()` (raises HTTPError for 4xx/5xx) and `data =
        response.json()`; if data["cod"] == 200, display_weather(data). except requests.exceptions.HTTPError uses
        match response.status_code with cases 400 Bad request, 401 Unauthorized (invalid API key), 403 Forbidden,
        404 Not found (city not found), 500, 502, 503, 504 and a wildcard; further except blocks handle
        ConnectionError, Timeout, TooManyRedirects and RequestException. Errors go to display_error, which shows the
        message in the temperature label at 30px and clears the emoji and description. display_weather converts
        data["main"]["temp"] from Kelvin (Celsius = K - 273.15, Fahrenheit = K * 9/5 - 459.67), shows it with
        `:.0f` and a degree sign, resets the font size to 75px, reads data["weather"][0]["id"] and
        ["description"], and picks an emoji with a static method get_weather_emoji(weather_id): 200-232
        thunderstorm, 300-321 drizzle, 500-531 rain, 600-622 snow, 701-741 mist/fog, 762 volcanic ash, 771 squall,
        781 tornado, 800 clear sky, 801-804 clouds, otherwise "".
    """,
    objectives=[
        "Request JSON from a real API with an API key",
        "Handle HTTP errors with raise_for_status and match-case on status codes",
        "Catch network exceptions (connection, timeout, redirects)",
        "Extract nested values, convert units and map IDs to emojis in a PyQt5 app",
    ],
    why="""
        This is a complete portfolio project: GUI, API, JSON, error handling and data conversion together. Robust
        error handling is what separates a demo from an app other people can use.
    """,
    terms=["API key", "OpenWeatherMap", "raise_for_status", "HTTPError", "status code", "match-case",
           "ConnectionError", "Timeout", "TooManyRedirects", "RequestException", "Kelvin", "static method", "weather ID"],
    concepts=[
        C("API key", "A secret string identifying your account; it goes in the URL (appid=...). Keep it out of shared code."),
        C("raise_for_status()", "requests doesn't raise on 404/500 by itself; this method raises requests.exceptions.HTTPError for 4xx/5xx responses so your except block can handle them."),
        C("match-case on status codes", "case 400 / 401 / 403 / 404 / 500 / 502 / 503 / 504 each produce a specific message; case _ is the wildcard for everything else."),
        C("Network exceptions", "ConnectionError (no internet), Timeout, TooManyRedirects and the general RequestException, all in requests.exceptions."),
        C("Kelvin conversions", "The API returns Kelvin by default. Celsius = K - 273.15; Fahrenheit = K * 9/5 - 459.67."),
        C("Static method", "@staticmethod get_weather_emoji(weather_id) belongs to the class but needs no self: a utility that maps an ID range to an emoji."),
    ],
    examples=[
        X("The weather app (shortened style sheet)", r'''
            import sys
            import requests
            from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit,
                                         QPushButton, QVBoxLayout)
            from PyQt5.QtCore import Qt


            class WeatherApp(QWidget):
                def __init__(self):
                    super().__init__()
                    self.city_label = QLabel("Enter city name: ", self)
                    self.city_input = QLineEdit(self)
                    self.get_weather_button = QPushButton("Get Weather", self)
                    self.temperature_label = QLabel(self)
                    self.emoji_label = QLabel(self)
                    self.description_label = QLabel(self)
                    self.initUI()

                def initUI(self):
                    self.setWindowTitle("Weather App")
                    vbox = QVBoxLayout()
                    for widget in (self.city_label, self.city_input, self.get_weather_button,
                                   self.temperature_label, self.emoji_label, self.description_label):
                        vbox.addWidget(widget)
                    self.setLayout(vbox)

                    for widget in (self.city_label, self.city_input, self.temperature_label,
                                   self.emoji_label, self.description_label):
                        widget.setAlignment(Qt.AlignCenter)

                    self.city_label.setObjectName("city_label")
                    self.city_input.setObjectName("city_input")
                    self.get_weather_button.setObjectName("get_weather_button")
                    self.temperature_label.setObjectName("temperature_label")
                    self.emoji_label.setObjectName("emoji_label")
                    self.description_label.setObjectName("description_label")

                    self.setStyleSheet("""
                        QLabel, QPushButton{ font-family: calibri; }
                        QLabel#city_label{ font-size: 40px; font-style: italic; }
                        QLineEdit#city_input{ font-size: 40px; }
                        QPushButton#get_weather_button{ font-size: 30px; font-weight: bold; }
                        QLabel#temperature_label{ font-size: 75px; }
                        QLabel#emoji_label{ font-size: 100px; font-family: Segoe UI emoji; }
                        QLabel#description_label{ font-size: 50px; }
                    """)

                    self.get_weather_button.clicked.connect(self.get_weather)

                def get_weather(self):
                    api_key = "YOUR_API_KEY"          # paste your own key
                    city = self.city_input.text()
                    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

                    try:
                        response = requests.get(url)
                        response.raise_for_status()
                        data = response.json()
                        if data["cod"] == 200:
                            self.display_weather(data)
                    except requests.exceptions.HTTPError as http_error:
                        match response.status_code:
                            case 400:
                                self.display_error("Bad request:\nPlease check your input")
                            case 401:
                                self.display_error("Unauthorized:\nInvalid API key")
                            case 403:
                                self.display_error("Forbidden:\nAccess is denied")
                            case 404:
                                self.display_error("Not found:\nCity not found")
                            case 500:
                                self.display_error("Internal Server Error:\nPlease try again later")
                            case 502:
                                self.display_error("Bad Gateway:\nInvalid response from the server")
                            case 503:
                                self.display_error("Service Unavailable:\nServer is down")
                            case 504:
                                self.display_error("Gateway Timeout:\nNo response from the server")
                            case _:
                                self.display_error(f"HTTP error occurred:\n{http_error}")
                    except requests.exceptions.ConnectionError:
                        self.display_error("Connection Error:\nCheck your internet connection")
                    except requests.exceptions.Timeout:
                        self.display_error("Timeout Error:\nThe request timed out")
                    except requests.exceptions.TooManyRedirects:
                        self.display_error("Too many Redirects:\nCheck the URL")
                    except requests.exceptions.RequestException as req_error:
                        self.display_error(f"Request Error:\n{req_error}")

                def display_error(self, message):
                    self.temperature_label.setStyleSheet("font-size: 30px;")
                    self.temperature_label.setText(message)
                    self.emoji_label.clear()
                    self.description_label.clear()

                def display_weather(self, data):
                    self.temperature_label.setStyleSheet("font-size: 75px;")
                    temperature_k = data["main"]["temp"]
                    temperature_f = (temperature_k * 9 / 5) - 459.67
                    weather_id = data["weather"][0]["id"]
                    weather_description = data["weather"][0]["description"]

                    self.temperature_label.setText(f"{temperature_f:.0f}°F")
                    self.emoji_label.setText(self.get_weather_emoji(weather_id))
                    self.description_label.setText(weather_description)

                @staticmethod
                def get_weather_emoji(weather_id):
                    if 200 <= weather_id <= 232:
                        return "⛈"
                    elif 300 <= weather_id <= 321:
                        return "🌦"
                    elif 500 <= weather_id <= 531:
                        return "🌧"
                    elif 600 <= weather_id <= 622:
                        return "❄"
                    elif 701 <= weather_id <= 741:
                        return "🌫"
                    elif weather_id == 762:
                        return "🌋"
                    elif weather_id == 771:
                        return "💨"
                    elif weather_id == 781:
                        return "🌪"
                    elif weather_id == 800:
                        return "☀"
                    elif 801 <= weather_id <= 804:
                        return "☁"
                    else:
                        return ""


            if __name__ == "__main__":
                app = QApplication(sys.argv)
                weather_app = WeatherApp()
                weather_app.show()
                sys.exit(app.exec_())
        ''', "Needs PyQt5, requests, internet and your own free API key. Python 3.10+ for match-case.", desktop="PyQt5 requests"),
        X("The data part with a sample response (runs here)", r'''
            sample = {
                "weather": [{"id": 803, "main": "Clouds", "description": "broken clouds"}],
                "main": {"temp": 309.1, "humidity": 52},
                "name": "Houston",
                "cod": 200,
            }

            temperature_k = sample["main"]["temp"]
            temperature_c = temperature_k - 273.15
            temperature_f = (temperature_k * 9 / 5) - 459.67
            weather_id = sample["weather"][0]["id"]
            description = sample["weather"][0]["description"]

            print(f"{sample['name']}: {temperature_c:.1f}°C / {temperature_f:.0f}°F")
            print(weather_id, description)
        ''', "This is the shape of a real OpenWeatherMap response (trimmed). Note the list in data[\"weather\"][0]."),
    ],
    syntax=[
        S('url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"', "Build the request URL"),
        S("response.raise_for_status()", "Turn 4xx/5xx into an HTTPError"),
        S("except requests.exceptions.HTTPError as http_error:", "Handle HTTP errors"),
        S("match response.status_code:\n    case 404:\n        ...\n    case _:\n        ...", "Pick a message by code"),
        S('data["main"]["temp"]', "Temperature in Kelvin"),
        S('data["weather"][0]["id"]', "Weather condition ID"),
        S("@staticmethod\ndef get_weather_emoji(weather_id):", "Utility method without self"),
    ],
    mistakes=[
        M("Expecting a try block to catch 404s on its own.", "requests returns 404 responses normally; call response.raise_for_status() to turn them into exceptions."),
        M("Using a brand-new API key immediately.", "It can take a while to activate; until then you get 401 Unauthorized."),
        M("Putting RequestException first.", "It's the parent of the others, so the specific except blocks would never run. List specific exceptions first."),
        M("Forgetting the [0] in data[\"weather\"][0].", "data[\"weather\"] is a list (of one dictionary); index it before using a key."),
        M("Not resetting the font size after an error.", "The 30px error style sticks, so the next temperature is tiny. Set 75px again in display_weather."),
        M("Committing your API key to a public repository.", "Anyone can use it. Keep keys in an environment variable or a config file you don't share."),
    ],
    accuracy=[
        "The transcript doesn't capture the emoji characters themselves; the ones here are reasonable choices for each condition group.",
        "Adding &units=metric (or imperial) to the URL makes the API return Celsius (or Fahrenheit) directly (beyond the video).",
        "Passing timeout=... to requests.get makes the Timeout handler actually useful; without it, a request can wait a long time.",
        QT_NOTE,
    ],
    guided=[
        G("Convert Kelvin to Fahrenheit and show no decimals. Expected output: `97°F`.",
          'temperature_k = 309.1\ntemperature_f = (temperature_k * 9 / 5) - ___\nprint(f"{temperature_f:.0f}°F")',
          'temperature_k = 309.1\ntemperature_f = (temperature_k * 9 / 5) - 459.67\nprint(f"{temperature_f:.0f}°F")',
          "The constant from the video: 459.67."),
    ],
    check=[
        Q("predict", "What is printed?", "36.0", "temperature_k = 309.15\nprint(round(temperature_k - 273.15, 1))"),
        Q("concept", "What does response.raise_for_status() do?", "It raises requests.exceptions.HTTPError if the response has a 4xx or 5xx status code; otherwise it does nothing."),
        Q("concept", "Which status code means the city wasn't found, and which means the API key is invalid?", "404 Not Found (city not found) and 401 Unauthorized (invalid API key)."),
    ],
    takeaways=[
        "requests.get(url) + raise_for_status() + response.json().",
        "match on response.status_code for clear HTTP error messages.",
        "Catch ConnectionError, Timeout, TooManyRedirects, then RequestException.",
        "K - 273.15 = °C; K * 9/5 - 459.67 = °F; weather ID ranges pick the emoji.",
    ],
    cards=[
        Card("concept", "Why call raise_for_status() inside the try block?", "requests doesn't raise for 4xx/5xx responses by itself; raise_for_status turns them into HTTPError so the except block can handle them."),
        Card("syntax", "Get the weather description from OpenWeatherMap data.", 'data["weather"][0]["description"]'),
        Card("predict", "What is printed?", "-459.67", "print(0 * 9 / 5 - 459.67)"),
        Card("debug", "The specific ConnectionError message never appears; RequestException's does. Why?", "except RequestException is listed first; it's the parent class, so it catches everything. Put specific exceptions first."),
        Card("explain", "Why is get_weather_emoji a static method?", "It doesn't use any instance or class data; it just maps a weather ID to an emoji, a utility that belongs with the class."),
        Card("apply", "Which emoji group is weather ID 803?", "801-804: clouds."),
        Card("concept", "What do the weather ID ranges 2xx, 3xx, 5xx, 6xx, 7xx, 800, 80x mean?", "Thunderstorm, drizzle, rain, snow, atmosphere (mist, ash, squall, tornado...), clear sky, clouds."),
    ],
    exercises=[
        E("beginner", "Kelvin converter",
          objective="Convert API temperatures for display.",
          prompt="""
              Write `to_celsius(k)`, `to_fahrenheit(k)` and `temperature_text(k, unit)` which returns e.g. `97°F` or
              `36°C` (no decimals) for unit "F" or "C".
          """,
          example_in='temperature_text(309.1, "F")', example_out="'97°F'",
          starter=r'''
              def to_celsius(k):
                  return k


              def to_fahrenheit(k):
                  return k


              def temperature_text(k, unit):
                  return f"{k}°{unit}"


              print(temperature_text(309.1, "F"), temperature_text(309.1, "C"))
          ''',
          hints=["Celsius: k - 273.15; Fahrenheit: k * 9 / 5 - 459.67",
                 'value = to_fahrenheit(k) if unit == "F" else to_celsius(k); return f"{value:.0f}°{unit}"'],
          tests=[T(expect=["97°F 36°C"]),
                 T(check="abs(to_celsius(273.15)) < 1e-9 and abs(to_fahrenheit(273.15) - 32) < 1e-9"),
                 T(check="temperature_text(0, 'F') == '-460°F' and temperature_text(300, 'C') == '27°C'")],
          solution=r'''
              def to_celsius(k):
                  return k - 273.15


              def to_fahrenheit(k):
                  return k * 9 / 5 - 459.67


              def temperature_text(k, unit):
                  value = to_fahrenheit(k) if unit == "F" else to_celsius(k)
                  return f"{value:.0f}°{unit}"


              print(temperature_text(309.1, "F"), temperature_text(309.1, "C"))
          ''',
          explain=":.0f rounds to a whole number, matching the video's display (95°F instead of 94.964...)."),
        E("intermediate", "Weather emoji",
          objective="Map ID ranges with chained comparisons.",
          prompt="""
              Complete the static method `get_weather_emoji(weather_id)` using the video's ranges:
              200-232 ⛈, 300-321 🌦, 500-531 🌧, 600-622 ❄, 701-741 🌫, 762 🌋, 771 💨, 781 🌪, 800 ☀, 801-804 ☁,
              anything else "".
          """,
          example_in="WeatherApp.get_weather_emoji(803)", example_out="'☁'",
          starter=r'''
              class WeatherApp:
                  @staticmethod
                  def get_weather_emoji(weather_id):
                      if weather_id >= 200 and weather_id <= 232:
                          return "⛈"
                      return ""


              for weather_id in [211, 803, 800, 500]:
                  print(weather_id, WeatherApp.get_weather_emoji(weather_id))
          ''',
          hints=["Use chained comparisons: elif 300 <= weather_id <= 321:",
                 "Exact codes use ==: elif weather_id == 762:",
                 "Finish with else: return \"\""],
          tests=[T(expect=["211 ⛈", "803 ☁", "800 ☀", "500 🌧"]),
                 T(check="[WeatherApp.get_weather_emoji(i) for i in (300, 321, 531, 600, 622, 701, 741, 762, 771, 781, 804)] == ['🌦', '🌦', '🌧', '❄', '❄', '🌫', '🌫', '🌋', '💨', '🌪', '☁']"),
                 T(check="[WeatherApp.get_weather_emoji(i) for i in (199, 233, 750, 805, 900)] == ['', '', '', '', '']", name="gaps return empty string")],
          solution=r'''
              class WeatherApp:
                  @staticmethod
                  def get_weather_emoji(weather_id):
                      if 200 <= weather_id <= 232:
                          return "⛈"
                      elif 300 <= weather_id <= 321:
                          return "🌦"
                      elif 500 <= weather_id <= 531:
                          return "🌧"
                      elif 600 <= weather_id <= 622:
                          return "❄"
                      elif 701 <= weather_id <= 741:
                          return "🌫"
                      elif weather_id == 762:
                          return "🌋"
                      elif weather_id == 771:
                          return "💨"
                      elif weather_id == 781:
                          return "🌪"
                      elif weather_id == 800:
                          return "☀"
                      elif 801 <= weather_id <= 804:
                          return "☁"
                      else:
                          return ""


              for weather_id in [211, 803, 800, 500]:
                  print(weather_id, WeatherApp.get_weather_emoji(weather_id))
          ''',
          explain="200 <= weather_id <= 232 is the chained comparison PyCharm suggests in the video; it's the same as two conditions joined with and."),
        E("problem", "Explain the error",
          objective="Use match-case to turn status codes into messages.",
          prompt="""
              Write `http_error_message(status_code)` returning the video's messages:
              400 `Bad request:\\nPlease check your input`, 401 `Unauthorized:\\nInvalid API key`,
              403 `Forbidden:\\nAccess is denied`, 404 `Not found:\\nCity not found`,
              500 `Internal Server Error:\\nPlease try again later`, 502 `Bad Gateway:\\nInvalid response from the server`,
              503 `Service Unavailable:\\nServer is down`, 504 `Gateway Timeout:\\nNo response from the server`,
              anything else `HTTP error occurred:\\n<status_code>`.
          """,
          example_in="http_error_message(404)", example_out="'Not found:\\nCity not found'",
          starter=r'''
              def http_error_message(status_code):
                  if status_code == 404:
                      return "Not found"
                  return "Error"


              print(http_error_message(404))
              print(http_error_message(418))
          ''',
          hints=["match status_code:\n    case 400:\n        return \"Bad request:\\nPlease check your input\"",
                 "Add a case for each code from the prompt.",
                 'case _:\n    return f"HTTP error occurred:\\n{status_code}"'],
          tests=[T(expect=["Not found:", "City not found", "HTTP error occurred:", "418"]),
                 T(check="[http_error_message(c).split(':')[0] for c in (400, 401, 403, 404, 500, 502, 503, 504)] == ['Bad request', 'Unauthorized', 'Forbidden', 'Not found', 'Internal Server Error', 'Bad Gateway', 'Service Unavailable', 'Gateway Timeout']"),
                 T(check="http_error_message(401) == 'Unauthorized:\\nInvalid API key' and http_error_message(503) == 'Service Unavailable:\\nServer is down' and http_error_message(504) == 'Gateway Timeout:\\nNo response from the server'"),
                 T(check="http_error_message(400) == 'Bad request:\\nPlease check your input' and http_error_message(502) == 'Bad Gateway:\\nInvalid response from the server' and http_error_message(500) == 'Internal Server Error:\\nPlease try again later' and http_error_message(403) == 'Forbidden:\\nAccess is denied'")],
          solution=r'''
              def http_error_message(status_code):
                  match status_code:
                      case 400:
                          return "Bad request:\nPlease check your input"
                      case 401:
                          return "Unauthorized:\nInvalid API key"
                      case 403:
                          return "Forbidden:\nAccess is denied"
                      case 404:
                          return "Not found:\nCity not found"
                      case 500:
                          return "Internal Server Error:\nPlease try again later"
                      case 502:
                          return "Bad Gateway:\nInvalid response from the server"
                      case 503:
                          return "Service Unavailable:\nServer is down"
                      case 504:
                          return "Gateway Timeout:\nNo response from the server"
                      case _:
                          return f"HTTP error occurred:\n{status_code}"


              print(http_error_message(404))
              print(http_error_message(418))
          ''',
          explain="match-case (lesson 19) reads cleanly for a list of fixed codes; the _ wildcard catches anything unexpected."),
        E("challenge", "Show the weather",
          objective="Update several widgets from API data and errors.",
          prompt="""
              Complete WeatherApp's `display_weather(data)` and `display_error(message)`:
              - display_weather: temperature label style `font-size: 75px;`, text like `97°F` (from Kelvin, no
                decimals), emoji label from get_weather_emoji, description label from data["weather"][0]["description"]
              - display_error: temperature label style `font-size: 30px;`, text = message, and clear the emoji and
                description labels
          """,
          example_in="display_weather(houston)", example_out="97°F / ☁ / broken clouds",
          starter=r'''
              from qtsim import QWidget, QLabel


              class WeatherApp(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.temperature_label = QLabel(self)
                      self.emoji_label = QLabel(self)
                      self.description_label = QLabel(self)

                  def display_error(self, message):
                      print(message)

                  def display_weather(self, data):
                      print(data)

                  @staticmethod
                  def get_weather_emoji(weather_id):
                      if 801 <= weather_id <= 804:
                          return "☁"
                      elif weather_id == 800:
                          return "☀"
                      return ""


              houston = {"weather": [{"id": 803, "description": "broken clouds"}], "main": {"temp": 309.1}, "cod": 200}
              app = WeatherApp()
              app.display_weather(houston)
              print(app.temperature_label.text(), app.emoji_label.text(), app.description_label.text())
          ''',
          hints=['temperature_f = (data["main"]["temp"] * 9 / 5) - 459.67, then setText(f"{temperature_f:.0f}°F")',
                 'self.emoji_label.setText(self.get_weather_emoji(data["weather"][0]["id"]))',
                 "display_error: setStyleSheet(\"font-size: 30px;\"), setText(message), then .clear() the other two labels"],
          tests=[T(expect=["97°F ☁ broken clouds"]),
                 T(check="(lambda a: (a.display_weather({'weather': [{'id': 803, 'description': 'broken clouds'}], 'main': {'temp': 309.1}}), a.display_error('Not found:\\nCity not found'), a.temperature_label.text(), a.emoji_label.text(), a.description_label.text(), a.temperature_label.styleSheet().replace(' ', ''))[2:])(WeatherApp()) == ('Not found:\\nCity not found', '', '', 'font-size:30px;')", name="error clears the other labels"),
                 T(check="(lambda a: (a.display_error('x'), a.display_weather({'weather': [{'id': 800, 'description': 'clear sky'}], 'main': {'temp': 302.6}}), a.temperature_label.styleSheet().replace(' ', ''), a.temperature_label.text(), a.emoji_label.text())[2:])(WeatherApp()) == ('font-size:75px;', '85°F', '☀')", name="font size reset after an error")],
          solution=r'''
              from qtsim import QWidget, QLabel


              class WeatherApp(QWidget):
                  def __init__(self):
                      super().__init__()
                      self.temperature_label = QLabel(self)
                      self.emoji_label = QLabel(self)
                      self.description_label = QLabel(self)

                  def display_error(self, message):
                      self.temperature_label.setStyleSheet("font-size: 30px;")
                      self.temperature_label.setText(message)
                      self.emoji_label.clear()
                      self.description_label.clear()

                  def display_weather(self, data):
                      self.temperature_label.setStyleSheet("font-size: 75px;")
                      temperature_k = data["main"]["temp"]
                      temperature_f = (temperature_k * 9 / 5) - 459.67
                      weather_id = data["weather"][0]["id"]
                      weather_description = data["weather"][0]["description"]

                      self.temperature_label.setText(f"{temperature_f:.0f}°F")
                      self.emoji_label.setText(self.get_weather_emoji(weather_id))
                      self.description_label.setText(weather_description)

                  @staticmethod
                  def get_weather_emoji(weather_id):
                      if 801 <= weather_id <= 804:
                          return "☁"
                      elif weather_id == 800:
                          return "☀"
                      return ""


              houston = {"weather": [{"id": 803, "description": "broken clouds"}], "main": {"temp": 309.1}, "cod": 200}
              app = WeatherApp()
              app.display_weather(houston)
              print(app.temperature_label.text(), app.emoji_label.text(), app.description_label.text())
          ''',
          explain="Both display methods fix the two bugs the video found: a stuck 30px font after an error and leftover emoji/description text."),
    ],
)

# ---------------------------------------------------------------- 092
lesson(
    92,
    summary="""
        Generating QR codes in a few minutes. In a terminal, `pip install qrcode[pil]`: the square brackets install
        extras (additional dependencies), here Pillow (PIL), which adds image functionality. `import qrcode`. Two
        pieces of information: a URL from `input("Enter the URL: ").strip()` (strip removes unnecessary
        whitespace) and a file path, e.g. "qr_code.png" (a name and a file type; it's saved in the project folder) or
        an absolute path such as the desktop folder (copied from the folder's properties) with double backslashes.
        Then `qr = qrcode.QRCode()` creates a QR code object, `qr.add_data(url)` adds the URL, `img =
        qr.make_image()` generates the image and `img.save(file_path)` saves it. Print "QR code was generated!" as a
        confirmation. Scanning the image with a phone opens the URL.
    """,
    objectives=[
        "Install a package with extras (qrcode[pil])",
        "Clean user input with strip()",
        "Create, fill and save a QR code with the qrcode library",
        "Choose relative vs absolute file paths (with escaped backslashes)",
    ],
    why="""
        QR codes link the physical world to URLs: posters, business cards, Wi-Fi details, tickets. It's also a nice
        example of how a few lines with the right library solve a real task.
    """,
    terms=["qrcode", "pip extras", "Pillow (PIL)", "strip()", "QRCode()", "add_data", "make_image", "save",
           "relative path", "absolute path", "escape sequence"],
    concepts=[
        C("pip extras", "pip install qrcode[pil] installs qrcode plus the optional Pillow dependency it needs to create images."),
        C("strip()", "Removes leading and trailing whitespace from the input, a best practice for URLs and names."),
        C("QRCode object", "qr = qrcode.QRCode(); qr.add_data(url) stores the data to encode."),
        C("make_image and save", "img = qr.make_image() builds the image; img.save(file_path) writes it (PNG here)."),
        C("File paths", "\"qr_code.png\" saves next to your script; an absolute Windows path needs double backslashes (\"C:\\\\Users\\\\...\") or a raw string r\"C:\\Users\\...\"."),
    ],
    examples=[
        X("The QR code generator", r'''
            import qrcode

            url = input("Enter the URL: ").strip()
            file_path = "qr_code.png"

            qr = qrcode.QRCode()
            qr.add_data(url)

            img = qr.make_image()
            img.save(file_path)

            print("QR code was generated!")
        ''', "Run pip install qrcode[pil] first. Open qr_code.png and scan it with your phone.", desktop="qrcode[pil]"),
        X("Input cleaning and paths (runs here)", r'''
            raw = "   https://www.youtube.com/   "
            url = raw.strip()
            print(repr(raw))
            print(repr(url))

            desktop = "C:\\Users\\Bro\\Desktop\\qr_code.png"
            same = r"C:\Users\Bro\Desktop\qr_code.png"
            print(desktop)
            print(desktop == same)
        ''', "strip() removes the spaces a user might paste. Doubling backslashes and using a raw string give the same path."),
    ],
    syntax=[
        S("pip install qrcode[pil]", "Install with the Pillow extra"),
        S('url = input("Enter the URL: ").strip()', "Clean input"),
        S("qr = qrcode.QRCode()", "Create a QR code object"),
        S("qr.add_data(url)", "Add the data"),
        S("img = qr.make_image()", "Generate the image"),
        S("img.save(file_path)", "Save it"),
    ],
    mistakes=[
        M("Installing qrcode without [pil].", "make_image needs an image library; include the extra: pip install qrcode[pil]."),
        M("Single backslashes in an absolute Windows path.", "\\U, \\n... are escape sequences. Double them or use a raw string."),
        M("Forgetting the file extension.", "Pick a type such as .png so the image opens properly."),
        M("Forgetting img.save(...).", "The QR code only exists in memory until you save it."),
    ],
    accuracy=[
        "qrcode.make(url) (beyond the video) is a one-line shortcut for QRCode + add_data + make_image.",
        "In many shells the square brackets need quotes: pip install \"qrcode[pil]\".",
        "The exercises use a small stand-in for the qrcode library so they run in the browser; the calls are identical.",
    ],
    guided=[
        G("Remove the spaces around the pasted URL. Expected output: `'https://example.com'`.",
          'url = "  https://example.com  ".___()\nprint(repr(url))',
          'url = "  https://example.com  ".strip()\nprint(repr(url))',
          "Which string method removes whitespace at both ends?"),
    ],
    check=[
        Q("predict", "What is printed?", "True", 'print("C:\\\\Desktop\\\\qr.png" == r"C:\\Desktop\\qr.png")'),
        Q("concept", "What do the square brackets in pip install qrcode[pil] do?", "They install extras: additional optional dependencies (here Pillow) that give the library more functionality."),
        Q("concept", "List the four qrcode steps from the video in order.", "qr = qrcode.QRCode(); qr.add_data(url); img = qr.make_image(); img.save(file_path)."),
    ],
    takeaways=[
        "pip install qrcode[pil] (extras in square brackets).",
        "input(...).strip() for clean URLs.",
        "QRCode() -> add_data -> make_image -> save.",
        "Absolute Windows paths: double backslashes or a raw string.",
    ],
    cards=[
        Card("syntax", "Create and save a QR code for url to qr.png.", "qr = qrcode.QRCode()\nqr.add_data(url)\nimg = qr.make_image()\nimg.save(\"qr.png\")"),
        Card("concept", "What are pip extras?", "Optional additional dependencies, requested with square brackets: pip install package[extra]."),
        Card("predict", "What is printed?", "5", 'print(len("  hello  ".strip()))'),
        Card("debug", "SyntaxError (unicode error) for this path. Fix?", "\\U starts an escape sequence. Use double backslashes or a raw string: r\"C:\\Users\\Bro\\Desktop\\qr.png\".", 'file_path = "C:\\Users\\Bro\\Desktop\\qr.png"'),
        Card("explain", "Why strip() the URL?", "Users often paste or type extra spaces or newlines; they'd become part of the QR code data and could break the link."),
        Card("apply", "Save the QR code to your desktop on Windows.", 'img.save(r"C:\\Users\\<you>\\Desktop\\qr_code.png")'),
    ],
    exercises=[
        E("beginner", "QR code generator",
          objective="Follow the qrcode steps with cleaned input.",
          prompt="""
              Ask `Enter the URL: `, strip it, create a QR code for it, save it to `qr_code.png` and print
              `QR code was generated!`. (The setup defines a stand-in `qrcode` with the same methods as the real
              library.)
          """,
          example_in="  https://www.youtube.com/  ", example_out="QR code was generated!",
          starter=r'''
              # --- setup: stand-in for the qrcode library (same method names) ---
              class _Image:
                  def __init__(self, data):
                      self.data = data
                  def save(self, path):
                      with open(path, "w") as f:
                          f.write("QR:" + self.data)

              class qrcode:
                  class QRCode:
                      def __init__(self):
                          self.data = ""
                      def add_data(self, data):
                          self.data += data
                      def make_image(self):
                          return _Image(self.data)
              # --- end of setup ---

              url = input("Enter the URL: ")
              file_path = "qr_code.png"

              print("QR code was generated!")
          ''',
          hints=['Add .strip() after input(...).',
                 "qr = qrcode.QRCode(), qr.add_data(url), img = qr.make_image(), img.save(file_path)"],
          tests=[T(stdin=["  https://www.youtube.com/  "], expect=["QR code was generated!"],
                   check="open('qr_code.png').read() == 'QR:https://www.youtube.com/'"),
                 T(stdin=["https://example.com"], check="open('qr_code.png').read() == 'QR:https://example.com'")],
          solution=r'''
              # --- setup: stand-in for the qrcode library (same method names) ---
              class _Image:
                  def __init__(self, data):
                      self.data = data
                  def save(self, path):
                      with open(path, "w") as f:
                          f.write("QR:" + self.data)

              class qrcode:
                  class QRCode:
                      def __init__(self):
                          self.data = ""
                      def add_data(self, data):
                          self.data += data
                      def make_image(self):
                          return _Image(self.data)
              # --- end of setup ---

              url = input("Enter the URL: ").strip()
              file_path = "qr_code.png"

              qr = qrcode.QRCode()
              qr.add_data(url)
              img = qr.make_image()
              img.save(file_path)

              print("QR code was generated!")
          ''',
          explain="On your computer, delete the setup block and `import qrcode`; the remaining lines are exactly the video's program."),
        E("intermediate", "Build the file path",
          objective="Join folders and file names, adding a default extension.",
          prompt="""
              Write `qr_path(folder, name)`: add `.png` to name unless it already ends with .png (any case), then join
              it to the Windows folder with a single backslash (don't double a trailing backslash). If folder is "",
              return just the file name (relative path).
          """,
          example_in='qr_path("C:\\\\Users\\\\Bro\\\\Desktop", "qr_code")', example_out="'C:\\\\Users\\\\Bro\\\\Desktop\\\\qr_code.png'",
          starter=r'''
              def qr_path(folder, name):
                  return folder + name


              print(qr_path("C:\\Users\\Bro\\Desktop", "qr_code"))
          ''',
          hints=['if not name.lower().endswith(".png"): name += ".png"',
                 'if folder == "": return name',
                 'return folder.rstrip("\\\\") + "\\\\" + name'],
          tests=[T(expect=["C:\\Users\\Bro\\Desktop\\qr_code.png"]),
                 T(check="qr_path('C:\\\\Temp\\\\', 'code.PNG') == 'C:\\\\Temp\\\\code.PNG'"),
                 T(check="qr_path('', 'qr_code') == 'qr_code.png'")],
          solution=r'''
              def qr_path(folder, name):
                  if not name.lower().endswith(".png"):
                      name += ".png"
                  if folder == "":
                      return name
                  return folder.rstrip("\\") + "\\" + name


              print(qr_path("C:\\Users\\Bro\\Desktop", "qr_code"))
          ''',
          explain="\"\\\\\" in code is one backslash in the string. rstrip avoids a double separator when the folder already ends with one."),
        E("problem", "A batch of QR codes",
          objective="Generate several files in a loop and skip bad input.",
          prompt="""
              Write `make_all(urls)` that strips each URL, skips empty ones, saves a QR code for each remaining URL as
              `qr_1.png`, `qr_2.png`, ... (numbered in order of saved files) and returns the list of file names.
          """,
          example_in='make_all(["https://a.com", "  ", "https://b.com "])', example_out="['qr_1.png', 'qr_2.png']",
          starter=r'''
              # --- setup: stand-in for the qrcode library (same method names) ---
              class _Image:
                  def __init__(self, data):
                      self.data = data
                  def save(self, path):
                      with open(path, "w") as f:
                          f.write("QR:" + self.data)

              class qrcode:
                  class QRCode:
                      def __init__(self):
                          self.data = ""
                      def add_data(self, data):
                          self.data += data
                      def make_image(self):
                          return _Image(self.data)
              # --- end of setup ---


              def make_all(urls):
                  return []


              print(make_all(["https://a.com", "  ", "https://b.com "]))
          ''',
          hints=["cleaned = [u.strip() for u in urls if u.strip()]",
                 'for number, url in enumerate(cleaned, start=1): file_path = f"qr_{number}.png"',
                 "Make a new qrcode.QRCode() for each URL, then add_data, make_image, save, and append the path."],
          tests=[T(expect=["['qr_1.png', 'qr_2.png']"]),
                 T(check="make_all(['x', 'y', 'z'])[-1] == 'qr_3.png' and open('qr_2.png').read() == 'QR:y'"),
                 T(check="make_all(['', '   ']) == []")],
          solution=r'''
              # --- setup: stand-in for the qrcode library (same method names) ---
              class _Image:
                  def __init__(self, data):
                      self.data = data
                  def save(self, path):
                      with open(path, "w") as f:
                          f.write("QR:" + self.data)

              class qrcode:
                  class QRCode:
                      def __init__(self):
                          self.data = ""
                      def add_data(self, data):
                          self.data += data
                      def make_image(self):
                          return _Image(self.data)
              # --- end of setup ---


              def make_all(urls):
                  cleaned = [u.strip() for u in urls if u.strip()]
                  paths = []
                  for number, url in enumerate(cleaned, start=1):
                      file_path = f"qr_{number}.png"
                      qr = qrcode.QRCode()
                      qr.add_data(url)
                      img = qr.make_image()
                      img.save(file_path)
                      paths.append(file_path)
                  return paths


              print(make_all(["https://a.com", "  ", "https://b.com "]))
          ''',
          explain="A fresh QRCode per URL matters: add_data adds to the existing data, so reusing one object would mix URLs together."),
        E("challenge", "File names from URLs",
          objective="Turn a URL into a safe file name with regular expressions.",
          prompt="""
              Write `safe_name(url)`: remove `http://` or `https://`, replace every run of characters that aren't
              letters or digits with a single `_`, strip `_` from both ends, cut to at most 40 characters, and add
              `.png`. If nothing is left, use `qr_code.png`.
          """,
          example_in='safe_name("https://www.youtube.com/@BroCodez")', example_out="'www_youtube_com_BroCodez.png'",
          starter=r'''
              import re


              def safe_name(url):
                  return url + ".png"


              print(safe_name("https://www.youtube.com/@BroCodez"))
          ''',
          hints=['name = re.sub(r"^https?://", "", url)', 'name = re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_")[:40]',
                 'return (name or "qr_code") + ".png"'],
          tests=[T(expect=["www_youtube_com_BroCodez.png"]),
                 T(check="safe_name('http://example.com/a?b=1&c=2') == 'example_com_a_b_1_c_2.png' and safe_name('https://') == 'qr_code.png'"),
                 T(check="len(safe_name('https://' + 'a' * 100)) == 44")],
          solution=r'''
              import re


              def safe_name(url):
                  name = re.sub(r"^https?://", "", url.strip())
                  name = re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_")[:40]
                  return (name or "qr_code") + ".png"


              print(safe_name("https://www.youtube.com/@BroCodez"))
          ''',
          explain="Characters like / ? : are not allowed in Windows file names; replacing them gives every QR code a readable, valid name."),
    ],
)

# ---------------------------------------------------------------- 093
lesson(
    93,
    summary="""
        An MP3 player in the console. Put a folder called music (with a few MP3 files, e.g. from YouTube's audio
        library) in the project folder. Import os (interacts with the operating system) and pygame (pip install
        pygame), whose built-in audio mixer loads and plays sounds; setting
        `os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"` before importing pygame hides its support message. main()
        runs `if __name__ == "__main__"`. It initialises the mixer in a try block (`pygame.mixer.init()`, except
        pygame.error as e: print "Audio initialization failed" and return), sets folder = "music" and returns with
        f"Folder '{folder}' not found" if `not os.path.isdir(folder)`. `mp3_files = [file for file in
        os.listdir(folder) if file.endswith(".mp3")]`; if the list is empty print "No mp3 files found". A while True
        loop prints "**** MP3 Player ****", "My Song List:" and each song with `for index, song in
        enumerate(mp3_files, start=1)` (enumerate returns (number, item) tuples). `choice_input = input("Enter the
        song # to play (or 'Q' to quit): ")`: Q (with .upper()) prints "Goodbye!" and breaks; not isdigit() prints
        "Please enter a valid number" and continues; otherwise `choice = int(choice_input) - 1` and if
        `0 <= choice < len(mp3_files)` call play_music(folder, mp3_files[choice]) else "Invalid choice".
        play_music builds `file_path = os.path.join(folder, song_name)`, checks os.path.exists, then
        `pygame.mixer.music.load(file_path)` and `.play()`, prints "Now playing: ..." and the commands, and loops on
        `command = input("> ").upper()`: P pause(), R unpause(), S stop() and return, else "Invalid command".
    """,
    objectives=[
        "List and filter files with os.listdir, os.path.isdir and a list comprehension",
        "Number menu items with enumerate(start=1)",
        "Validate menu input with upper(), isdigit() and a range check",
        "Control playback with pygame.mixer.music and nested input loops",
    ],
    why="""
        Menu-driven loops, input validation and working with files and folders are the backbone of countless
        command-line tools. This final project combines them with a third-party library.
    """,
    terms=["os module", "os.listdir", "os.path.isdir", "os.path.join", "os.path.exists", "pygame", "mixer",
           "list comprehension", "enumerate", "isdigit", "continue", "break", "os.environ"],
    concepts=[
        C("Files in a folder", "os.listdir(folder) lists names; [f for f in os.listdir(folder) if f.endswith(\".mp3\")] keeps only MP3 files."),
        C("os.path helpers", "isdir(folder) checks that a folder exists, join(folder, name) builds a path with the right separator, exists(path) checks a file."),
        C("enumerate(start=1)", "Gives (number, item) pairs so the menu shows 1, 2, 3... while list indexes start at 0 (hence int(choice) - 1)."),
        C("Validating choices", "upper() accepts q or Q; isdigit() rejects text like 'pizza'; 0 <= choice < len(list) rejects numbers out of range."),
        C("pygame.mixer.music", "load(path) then play(); pause(), unpause() and stop() control playback."),
        C("break vs continue", "break leaves the loop (quit); continue skips to the next round (ask again)."),
    ],
    examples=[
        X("The MP3 player", r'''
            import os
            os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
            import pygame


            def play_music(folder, song_name):
                file_path = os.path.join(folder, song_name)

                if not os.path.exists(file_path):
                    print("File not found")
                    return

                pygame.mixer.music.load(file_path)
                pygame.mixer.music.play()

                print(f"\nNow playing: {song_name}")
                print("Commands: [P]ause, [R]esume, [S]top")

                while True:
                    command = input("> ").upper()

                    if command == "P":
                        pygame.mixer.music.pause()
                        print("Paused")
                    elif command == "R":
                        pygame.mixer.music.unpause()
                        print("Resumed")
                    elif command == "S":
                        pygame.mixer.music.stop()
                        print("Stopped")
                        return
                    else:
                        print("Invalid command")


            def main():
                try:
                    pygame.mixer.init()
                except pygame.error as e:
                    print(f"Audio initialization failed: {e}")
                    return

                folder = "music"

                if not os.path.isdir(folder):
                    print(f"Folder '{folder}' not found")
                    return

                mp3_files = [file for file in os.listdir(folder) if file.endswith(".mp3")]

                if not mp3_files:
                    print("No mp3 files found")
                    return

                while True:
                    print("**** MP3 Player ****")
                    print("My Song List:")

                    for index, song in enumerate(mp3_files, start=1):
                        print(f"{index}. {song}")

                    choice_input = input("\nEnter the song # to play (or 'Q' to quit): ")

                    if choice_input.upper() == "Q":
                        print("Goodbye!")
                        break

                    if not choice_input.isdigit():
                        print("Please enter a valid number")
                        continue

                    choice = int(choice_input) - 1

                    if 0 <= choice < len(mp3_files):
                        play_music(folder, mp3_files[choice])
                    else:
                        print("Invalid choice")


            if __name__ == "__main__":
                main()
        ''', "Needs pygame and a music folder with .mp3 files next to main.py.", desktop="pygame"),
        X("Menu and validation without audio (runs here)", r'''
            import os
            import shutil

            shutil.rmtree("music", ignore_errors=True)           # setup: a fresh pretend music folder
            os.makedirs("music")
            for name in ["lofi.mp3", "jazz.mp3", "cover.jpg"]:
                open(os.path.join("music", name), "w").close()

            folder = "music"
            mp3_files = sorted(file for file in os.listdir(folder) if file.endswith(".mp3"))

            print("**** MP3 Player ****")
            for index, song in enumerate(mp3_files, start=1):
                print(f"{index}. {song}")

            for choice_input in ["2", "pizza", "7", "q"]:
                if choice_input.upper() == "Q":
                    print(f"{choice_input!r}: Goodbye!")
                elif not choice_input.isdigit():
                    print(f"{choice_input!r}: Please enter a valid number")
                elif 0 <= int(choice_input) - 1 < len(mp3_files):
                    print(f"{choice_input!r}: would play {mp3_files[int(choice_input) - 1]}")
                else:
                    print(f"{choice_input!r}: Invalid choice")
        ''', "cover.jpg is filtered out. sorted() makes the order predictable (os.listdir doesn't promise one)."),
    ],
    syntax=[
        S('mp3_files = [file for file in os.listdir(folder) if file.endswith(".mp3")]', "Filter files"),
        S("if not os.path.isdir(folder):", "Folder missing?"),
        S("for index, song in enumerate(mp3_files, start=1):", "Numbered menu"),
        S("if not choice_input.isdigit():\n    continue", "Ask again on bad input"),
        S("choice = int(choice_input) - 1", "Menu number -> list index"),
        S("file_path = os.path.join(folder, song_name)", "Build a path"),
        S("pygame.mixer.music.load(file_path)\npygame.mixer.music.play()", "Play"),
    ],
    mistakes=[
        M("Forgetting the - 1.", "Song 1 is index 0; without it you play the wrong song and the last number is out of range."),
        M("Calling int() before checking isdigit().", "int(\"pizza\") raises ValueError. Validate first, then convert."),
        M("Building paths with + \"/\" +.", "os.path.join uses the right separator for the operating system."),
        M("Using break where continue is meant.", "break quits the whole player; continue just asks again."),
        M("Setting PYGAME_HIDE_SUPPORT_PROMPT after importing pygame.", "The message is printed during import, so set the variable first."),
    ],
    accuracy=[
        "os.listdir returns names in an arbitrary order; sorted(...) gives a stable menu (the video doesn't sort).",
        "isdigit() is False for negative numbers like \"-1\", which conveniently rejects them too.",
        "The exercises replace pygame's mixer with a stand-in that records calls, so they run in the browser.",
    ],
    guided=[
        G("Number the songs from 1. Expected output: `1. lofi.mp3` then `2. jazz.mp3`.",
          'mp3_files = ["lofi.mp3", "jazz.mp3"]\nfor index, song in enumerate(mp3_files, ___):\n    print(f"{index}. {song}")',
          'mp3_files = ["lofi.mp3", "jazz.mp3"]\nfor index, song in enumerate(mp3_files, start=1):\n    print(f"{index}. {song}")',
          "enumerate takes a keyword argument for the first number."),
    ],
    check=[
        Q("predict", "What is printed?", "False True", 'print("pizza".isdigit(), "42".isdigit())'),
        Q("predict", "What is printed?", "['a.mp3', 'c.mp3']", 'files = ["a.mp3", "b.wav", "c.mp3", "notes.txt"]\nprint([f for f in files if f.endswith(".mp3")])'),
        Q("concept", "Why does the player compute choice = int(choice_input) - 1?", "The menu numbers start at 1 (enumerate start=1) but list indexes start at 0."),
    ],
    takeaways=[
        "os.listdir + list comprehension + endswith filters files.",
        "os.path.isdir / exists / join for safe file handling.",
        "enumerate(start=1) for menus; subtract 1 for the index.",
        "Validate input (upper, isdigit, range) before using it; break quits, continue retries.",
    ],
    cards=[
        Card("syntax", "List only .mp3 files in folder.", '[file for file in os.listdir(folder) if file.endswith(".mp3")]'),
        Card("concept", "What does enumerate(items, start=1) produce?", "Tuples (number, item) numbered from 1."),
        Card("predict", "What is printed?", "1. a\n2. b", 'for i, s in enumerate(["a", "b"], start=1):\n    print(f"{i}. {s}")'),
        Card("debug", "Typing 'pizza' crashes the player with ValueError. Fix?", "Check choice_input.isdigit() before int(); if it isn't a number print a message and continue.", "choice = int(choice_input) - 1"),
        Card("explain", "Why check 0 <= choice < len(mp3_files)?", "A number can still be out of range (e.g. 42069 or 0); indexing with it would crash."),
        Card("apply", "Pause the currently playing song with pygame.", "pygame.mixer.music.pause()  # pygame.mixer.music.unpause() to resume"),
    ],
    exercises=[
        E("beginner", "Find the MP3 files",
          objective="Filter a folder's files with a list comprehension.",
          prompt="""
              Write `get_mp3_files(folder)` returning the sorted names of the .mp3 files in folder, or an empty list
              if the folder doesn't exist.
          """,
          example_in='get_mp3_files("music")', example_out="['beat.mp3', 'chill.mp3', 'lofi.mp3']",
          starter=r'''
              import os
              import shutil

              shutil.rmtree("music", ignore_errors=True)             # setup: a fresh pretend music folder
              os.makedirs("music")
              for name in ["lofi.mp3", "cover.jpg", "chill.mp3", "notes.txt", "beat.mp3"]:
                  open(os.path.join("music", name), "w").close()


              def get_mp3_files(folder):
                  return os.listdir(folder)


              print(get_mp3_files("music"))
          ''',
          hints=["if not os.path.isdir(folder): return []",
                 'return sorted([file for file in os.listdir(folder) if file.endswith(".mp3")])'],
          tests=[T(expect=["['beat.mp3', 'chill.mp3', 'lofi.mp3']"]),
                 T(check="get_mp3_files('musicc') == []", name="missing folder"),
                 T(check="(os.makedirs('empty_folder', exist_ok=True), get_mp3_files('empty_folder'))[1] == []")],
          solution=r'''
              import os
              import shutil

              shutil.rmtree("music", ignore_errors=True)             # setup: a fresh pretend music folder
              os.makedirs("music")
              for name in ["lofi.mp3", "cover.jpg", "chill.mp3", "notes.txt", "beat.mp3"]:
                  open(os.path.join("music", name), "w").close()


              def get_mp3_files(folder):
                  if not os.path.isdir(folder):
                      return []
                  return sorted([file for file in os.listdir(folder) if file.endswith(".mp3")])


              print(get_mp3_files("music"))
          ''',
          explain="isdir guards against a misspelled folder (like the video's 'musicc'); the comprehension keeps only names ending in .mp3."),
        E("intermediate", "The song menu",
          objective="Print a numbered menu with enumerate.",
          prompt="""
              Write `show_menu(mp3_files)` that prints `**** MP3 Player ****`, `My Song List:` and then each song as
              `<number>. <name>` starting at 1.
          """,
          example_in='show_menu(["beat.mp3", "chill.mp3"])', example_out="**** MP3 Player ****\nMy Song List:\n1. beat.mp3\n2. chill.mp3",
          starter=r'''
              def show_menu(mp3_files):
                  for song in mp3_files:
                      print(song)


              show_menu(["beat.mp3", "chill.mp3", "lofi.mp3"])
          ''',
          hints=['print("**** MP3 Player ****") and print("My Song List:") first',
                 'for index, song in enumerate(mp3_files, start=1): print(f"{index}. {song}")'],
          tests=[T(expect=["**** MP3 Player ****", "My Song List:", "1. beat.mp3", "2. chill.mp3", "3. lofi.mp3"])],
          solution=r'''
              def show_menu(mp3_files):
                  print("**** MP3 Player ****")
                  print("My Song List:")
                  for index, song in enumerate(mp3_files, start=1):
                      print(f"{index}. {song}")


              show_menu(["beat.mp3", "chill.mp3", "lofi.mp3"])
          ''',
          explain="enumerate hands you the number and the song together, numbered from 1 for humans."),
        E("problem", "Understand the choice",
          objective="Validate menu input step by step.",
          prompt="""
              Write `parse_choice(choice_input, song_count)` returning: `"quit"` for q/Q; `"Please enter a valid
              number"` if it isn't all digits; `"Invalid choice"` if the number is outside 1..song_count; otherwise
              the list index (int, number - 1).
          """,
          example_in='parse_choice("2", 5)', example_out="1",
          starter=r'''
              def parse_choice(choice_input, song_count):
                  return int(choice_input) - 1


              for typed in ["2", "q", "pizza", "42069", "0"]:
                  print(repr(parse_choice(typed, 5)))
          ''',
          hints=['if choice_input.upper() == "Q": return "quit"',
                 'if not choice_input.isdigit(): return "Please enter a valid number"',
                 'choice = int(choice_input) - 1; return choice if 0 <= choice < song_count else "Invalid choice"'],
          tests=[T(expect=["1", "'quit'", "'Please enter a valid number'", "'Invalid choice'", "'Invalid choice'"]),
                 T(check="parse_choice('Q', 3) == 'quit' and parse_choice('3', 3) == 2 and parse_choice('-1', 3) == 'Please enter a valid number' and parse_choice('', 3) == 'Please enter a valid number'")],
          solution=r'''
              def parse_choice(choice_input, song_count):
                  if choice_input.upper() == "Q":
                      return "quit"
                  if not choice_input.isdigit():
                      return "Please enter a valid number"
                  choice = int(choice_input) - 1
                  if 0 <= choice < song_count:
                      return choice
                  return "Invalid choice"


              for typed in ["2", "q", "pizza", "42069", "0"]:
                  print(repr(parse_choice(typed, 5)))
          ''',
          explain="Order matters: check for Q, then digits, and only then convert and range-check, exactly like the video's loop."),
        E("challenge", "The whole player",
          objective="Combine the menu loop and the playback command loop.",
          prompt="""
              Finish the player. The setup provides a stand-in `pygame` whose mixer records what you call.
              - play_music(folder, song_name): build the path with os.path.join, print `File not found` and return if
                it doesn't exist; otherwise load and play it, print `Now playing: <song>`, then loop on
                `input("> ").upper()`: P pause + `Paused`, R unpause + `Resumed`, S stop + `Stopped` and return,
                anything else `Invalid command`
              - main(): loop showing the numbered songs, read the choice, `Goodbye!` and break on Q,
                `Please enter a valid number` (continue), `Invalid choice`, or play the song
          """,
          example_in="1, P, R, S, Q", example_out="Now playing: beat.mp3\nPaused\nResumed\nStopped\nGoodbye!",
          starter=r'''
              import os
              import shutil

              # --- setup: a fresh pretend music folder and a stand-in for pygame's mixer ---
              shutil.rmtree("music", ignore_errors=True)
              os.makedirs("music")
              for name in ["beat.mp3", "chill.mp3"]:
                  open(os.path.join("music", name), "w").close()

              class _Music:
                  def __init__(self):
                      self.log = []
                  def load(self, path):
                      self.log.append(("load", path))
                  def play(self):
                      self.log.append("play")
                  def pause(self):
                      self.log.append("pause")
                  def unpause(self):
                      self.log.append("unpause")
                  def stop(self):
                      self.log.append("stop")

              class pygame:
                  class mixer:
                      music = _Music()
                      @staticmethod
                      def init():
                          pass
              # --- end of setup ---


              def play_music(folder, song_name):
                  pass


              def main():
                  folder = "music"
                  mp3_files = sorted(f for f in os.listdir(folder) if f.endswith(".mp3"))
                  while True:
                      for index, song in enumerate(mp3_files, start=1):
                          print(f"{index}. {song}")
                      choice_input = input("Enter the song # to play (or 'Q' to quit): ")
                      break


              if __name__ == "__main__":
                  main()
          ''',
          hints=["play_music: file_path = os.path.join(folder, song_name); then pygame.mixer.music.load(file_path) and .play()",
                 'Command loop: while True: command = input("> ").upper() with if/elif for P, R, S (return after Stopped)',
                 "main: Q -> print Goodbye! and break; not isdigit -> message and continue; range check -> play_music(folder, mp3_files[choice])"],
          tests=[T(stdin=["1", "P", "R", "S", "Q"], expect=["Now playing: beat.mp3", "Paused", "Resumed", "Stopped", "Goodbye!"]),
                 T(stdin=["pizza", "9", "2", "x", "s", "q"], expect=["Please enter a valid number", "Invalid choice", "Now playing: chill.mp3", "Invalid command", "Stopped", "Goodbye!"]),
                 T(stdin=["2", "S", "Q"], check="pygame.mixer.music.log[-3:] == [('load', os.path.join('music', 'chill.mp3')), 'play', 'stop']", name="mixer calls"),
                 T(stdin=["q"], check="(lambda: (play_music('music', 'nope.mp3'), True)[1])()", name="missing file doesn't crash")],
          solution=r'''
              import os
              import shutil

              # --- setup: a fresh pretend music folder and a stand-in for pygame's mixer ---
              shutil.rmtree("music", ignore_errors=True)
              os.makedirs("music")
              for name in ["beat.mp3", "chill.mp3"]:
                  open(os.path.join("music", name), "w").close()

              class _Music:
                  def __init__(self):
                      self.log = []
                  def load(self, path):
                      self.log.append(("load", path))
                  def play(self):
                      self.log.append("play")
                  def pause(self):
                      self.log.append("pause")
                  def unpause(self):
                      self.log.append("unpause")
                  def stop(self):
                      self.log.append("stop")

              class pygame:
                  class mixer:
                      music = _Music()
                      @staticmethod
                      def init():
                          pass
              # --- end of setup ---


              def play_music(folder, song_name):
                  file_path = os.path.join(folder, song_name)
                  if not os.path.exists(file_path):
                      print("File not found")
                      return

                  pygame.mixer.music.load(file_path)
                  pygame.mixer.music.play()
                  print(f"Now playing: {song_name}")
                  print("Commands: [P]ause, [R]esume, [S]top")

                  while True:
                      command = input("> ").upper()
                      if command == "P":
                          pygame.mixer.music.pause()
                          print("Paused")
                      elif command == "R":
                          pygame.mixer.music.unpause()
                          print("Resumed")
                      elif command == "S":
                          pygame.mixer.music.stop()
                          print("Stopped")
                          return
                      else:
                          print("Invalid command")


              def main():
                  pygame.mixer.init()
                  folder = "music"
                  mp3_files = sorted(f for f in os.listdir(folder) if f.endswith(".mp3"))
                  while True:
                      print("**** MP3 Player ****")
                      for index, song in enumerate(mp3_files, start=1):
                          print(f"{index}. {song}")
                      choice_input = input("Enter the song # to play (or 'Q' to quit): ")

                      if choice_input.upper() == "Q":
                          print("Goodbye!")
                          break
                      if not choice_input.isdigit():
                          print("Please enter a valid number")
                          continue

                      choice = int(choice_input) - 1
                      if 0 <= choice < len(mp3_files):
                          play_music(folder, mp3_files[choice])
                      else:
                          print("Invalid choice")


              if __name__ == "__main__":
                  main()
          ''',
          explain="Two nested loops: the menu loop picks songs; the command loop controls one song until S returns to the menu. Delete the setup and import pygame to hear real music."),
    ],
)

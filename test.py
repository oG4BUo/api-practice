import requests

response = requests.get("https://wttr.in/Tokyo?format=j1")
data = response.json()

current = data["current_condition"][0]
print(f"気温: {current['temp_C']}℃")
print(f"天気: {current['weatherDesc'][0]['value']}")
print(f"湿度: {current['humidity']}%")
print(f"風速: {current['windspeedKmph']}")
print(f"体感温度: {current['FeelsLikeC']}")

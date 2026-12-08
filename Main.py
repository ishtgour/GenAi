import requests

url = "https://www.themealdb.com/api/json/v1/1/random.php"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    meal = data["meals"][0]
    print(f"Dish: {meal['strMeal']}")
    print(f"Category: {meal['strCategory']}")
    print(f"Area: {meal['strArea']}")
else:
    print("failed", response.status_code)
# 🎃 Project: Pumpkin Planting Advisor

**Your mission:** Write a Python script that tells you the best day to plant your pumpkin seeds, based on the weather forecast.

---

## What the script should do

When you run the script, it should look at the next 7 days of weather and print a message for each day, telling you if it's a good or bad day for planting — and **why**.

Something like:

```
Saturday (May 31): 🌱 Looks good for planting!
Sunday (Jun 01):   ❌ Too much rain expected (5.1mm)
Monday (Jun 02):   ❌ It's a weekday
```

At the end, it should also print a short summary — like whether it found a good day or not.

---

## The rules for a "good planting day"

A day is good for planting **only if ALL of these are true:**

| Condition | Rule |
|-----------|------|
| 🌡️ Temperature | The maximum temperature of the day must be **above 10°C** |
| 🌧️ Rain | Less than **3mm** of rain is expected that day |
| 📅 Day of week | It must be a **Saturday or Sunday** (you're at school on weekdays!) |
| 🧊 Frost date | The day must be **after May 25** |

### Why May 25?
In Hungarian tradition, the days around May 13–25 are called **"Fagyos Szentek"** (Ice Saints). According to popular belief, cold snaps and even frost can happen before May 25, even if the weather seems warm. Planting before this date is risky for your seedlings.

If a day passes all other checks but is before May 25, your script should mention this in the output.

---

## Where to get the weather data

Use the **Open-Meteo API**. It's free, and you don't need to register or use an API key — perfect for a project like this!

**The URL you'll call:**
```
https://api.open-meteo.com/v1/forecast
```

**Read the docs here:** https://open-meteo.com/en/docs

You'll want to ask for **daily** forecast data. The two fields you need are:
- `temperature_2m_max` — the highest temperature of the day (in °C)
- `precipitation_sum` — how much rain is expected (in mm)

You also need to send the **latitude** and **longitude** of your location, and set `timezone` to `"auto"`.

To make the API call in Python, use the `requests` library:
```python
import requests
response = requests.get("https://api.open-meteo.com/v1/forecast", params={...})
data = response.json()
```

> **Tip:** Print out `data` first to see what the API actually returns. The structure will make sense once you see it!

---

## Configuration

The **location should be easy to change** — don't hardcode it deep in the script. Put the latitude, longitude, and a location name at the top of the file as variables, so anyone can swap them out.

You can find coordinates for any place on [Google Maps](https://maps.google.com) by right-clicking a spot and copying the numbers that appear.

---

## Messages to print

Here are some example messages for different situations. You don't have to copy these word for word — come up with your own wording if you like!

| Situation | Example message |
|-----------|----------------|
| Everything is perfect | `🌱 Saturday looks great for planting!` |
| Good day but before May 25 | `Saturday looks OK, but be careful — the Ice Saints say frost is still possible before May 25!` |
| Too cold | `❌ Sunday is too cold (8°C). Pumpkins need at least 10°C.` |
| Too much rain | `❌ Friday: too much rain expected (6mm). Wait for a drier day.` |
| It's a weekday | `❌ Tuesday is a weekday — you're at school!` |
| Multiple problems | Combine them: `❌ Monday: too cold AND it's a weekday.` |
| No good days found | `😕 No perfect days in the next 7 days. Check back tomorrow!` |

---

## Suggested steps to build this

You don't have to follow this order, but it might help:

1. **Get the API working first.** Just call it and print out what comes back. Don't try to do everything at once.
2. **Parse the dates and values** from the response into something usable (lists or a loop).
3. **Write the checks** one by one — temperature, rain, weekend, frost date.
4. **Build the messages** based on which checks pass and fail.
5. **Add the summary** at the end.
6. **Clean up** — make sure the location is easy to configure at the top.

---

## Things you'll probably need

- `import requests` — to call the API
- `from datetime import date` — to work with dates
- `date.weekday()` — returns 0 for Monday, 6 for Sunday (so 5 and 6 are the weekend)
- `date.fromisoformat("2025-05-31")` — converts a string like `"2025-05-31"` into a date object

If you don't have `requests` installed yet:
```
pip install requests
```

---

## Stretch goals (optional, if you want a challenge)

- Show how many days until May 25 if we're not there yet
- Highlight the **single best day** in the week with a special message
- Let the user pass the location as a command-line argument instead of changing the file

---

Good luck — and may your pumpkins grow big! 🎃

#--LOCATION-SETTINGS------
LATITUDE = 46.53
LONGITUDE = 19.90
#--LOCATION-SETTINGS------

import openmeteo_requests

import pandas as pd
import requests_cache
from retry_requests import retry

cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)

url = "https://api.open-meteo.com/v1/forecast"
params = {
	"latitude": 46.53,
	"longitude": 19.90,
	"daily": ["temperature_2m_max", "rain_sum"],
}
responses = openmeteo.weather_api(url, params=params)

response = responses[0]
print(f"Coordinates: {response.Latitude()}°N {response.Longitude()}°E")
print(f"Elevation: {response.Elevation()} m asl")
print(f"Timezone difference to GMT+0: {response.UtcOffsetSeconds()}s")

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": LATITUDE,
    "longitude": LONGITUDE,
    "daily": ["temperature_2m_max", "rain_sum"],
}
responses = openmeteo.weather_api(url, params=params)

response = responses[0]
print(f"Coordinates: {response.Latitude()}°N {response.Longitude()}°E")
print(f"Elevation: {response.Elevation()} m asl")
print(f"Timezone difference to GMT+0: {response.UtcOffsetSeconds()}s")

daily = response.Daily()
daily_temperature_2m_max = daily.Variables(0).ValuesAsNumpy()
daily_rain_sum = daily.Variables(1).ValuesAsNumpy()

daily_data = {"date": pd.date_range(
	start = pd.to_datetime(daily.Time(), unit = "s", utc = True),
	end =  pd.to_datetime(daily.TimeEnd(), unit = "s", utc = True),
	freq = pd.Timedelta(seconds = daily.Interval()),
	inclusive = "left"
)}

daily_data["temperature_2m_max"] = daily_temperature_2m_max
daily_data["rain_sum"] = daily_rain_sum

daily_dataframe = pd.DataFrame(data = daily_data)
print("\nDaily data\n", daily_dataframe)

days_of_week = daily_dataframe['date'].dt.day_name()
month_day = daily_dataframe['date'].dt.month * 100 + daily_dataframe['date'].dt.day

pos_date1 = daily_temperature_2m_max > 10
pos_date2 = daily_rain_sum < 3
pos_date3 = days_of_week.isin(['Saturday', 'Sunday'])
pos_date4 = month_day > 525
opportune_day = pos_date1 & pos_date2 & pos_date3 & pos_date4

conditions_df = pd.DataFrame({
    'day': days_of_week,
    'temp': pos_date1,
    'rain': pos_date2,
    'weekend': pos_date3,
    'after_may_25': pos_date4,
    'opportune_day': opportune_day
})
print("\nConditions Table\n", conditions_df)
opportune_dates = conditions_df.loc[
    conditions_df['opportune_day'], 'day'
]
count = len(opportune_dates)
if count == 0:
    print("There are no opportune days within a 7 day period")
elif count == 1:
    print(f"Only {opportune_dates.iloc[0]} is opportune")
elif count == 2:
    print(f"Both {opportune_dates.iloc[0]} and {opportune_dates.iloc[1]} are opportune")
else:
    print(*opportune_dates, sep=', ')
    print("are opportune")
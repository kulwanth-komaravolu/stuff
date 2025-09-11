import streamlit as st
import requests as req
import datetime
import matplotlib.pyplot as plt


def get_weather(city, api_key):
    url = (
        f"http://api.weatherstack.com/current?access_key={api_key}&query={city}&units=m"
    )
    try:
        res = req.get(url)
        res.raise_for_status()
        return res.json()
    except req.exceptions.RequestException as e:
        st.error(f"Error fetching current weather data: {e}")
        return None


def get_historical_weather(city, api_key, days):
    historical_data = {}
    st.info(
        "Note: The free Weatherstack API plan does not support historical data. "
        "Generating mock data for the plot."
    )
    for i in range(days):
        date = (datetime.datetime.today() - datetime.timedelta(days=i)).strftime(
            "%Y-%m-%d"
        )
        historical_data[date] = 20 + i

    print("Historical Data Retrieved:", historical_data)
    return historical_data


def plot_temperature_trend(today_temp, historical_data):
    sorted_dates = sorted(historical_data.keys())
    dates = sorted_dates + ["Today"]
    temperatures = [historical_data[d] for d in sorted_dates] + [today_temp]

    plt.figure(figsize=(8, 4))
    plt.plot(dates, temperatures, marker="o", linestyle="-", color="b")
    plt.xlabel("Date")
    plt.ylabel("Avg temperature (°C)")
    plt.title(f"Temperature Trend: Last {len(historical_data)} days & Today")
    plt.xticks(rotation=45)
    plt.grid(True)
    st.pyplot(plt)


def main():
    st.title("Real-Time Weather Monitoring Dashboard")
    st.sidebar.header("Settings")
    city = st.sidebar.text_input("Enter city name", "New York")

    try:
        api_key = st.secrets["api_key"]
    except KeyError:
        st.error(
            "API key not found. Please add 'api_key' to your '.streamlit/secrets.toml' file."
        )
        st.stop()

    if st.sidebar.button("Get Weather"):
        weather_data = get_weather(city, api_key)

        if weather_data and "current" in weather_data and "location" in weather_data:
            st.subheader(f"Current Weather in {weather_data['location']['name']}")
            today_temp = weather_data["current"]["temperature"]
            st.metric(label="Temperature (°C)", value=f"{today_temp} °C")
            st.metric(
                label="Humidity (%)", value=f"{weather_data['current']['humidity']}"
            )
            st.metric(
                label="Wind Speed (m/s)",
                value=f"{weather_data['current']['wind_speed']}",
            )
            st.write(
                f"**Weather Condition:** {weather_data['current']['weather_descriptions'][0]}"
            )
            st.write(
                f"**Observation Time:** {weather_data['current']['observation_time']}"
            )

            st.success("Weather data retrieved successfully!")

            historical_data = get_historical_weather(city, api_key, 7)
            if historical_data:
                st.subheader("Temperature Trend: Last Week and Today")
                plot_temperature_trend(today_temp, historical_data)
        else:
            st.error(
                "Failed to retrieve current weather data. Check city name or API key."
            )


if __name__ == "__main__":
    main()

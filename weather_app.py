import streamlit as st
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import pytz

# --- Load Data ---
df = pd.read_csv("weather_data_large.csv")

# --- Page Config ---
st.set_page_config(
    page_title="🌐 Advanced Weather Dashboard",
    layout="wide",
    page_icon="⛅",
)

# --- CSS Styling ---
st.markdown("""
<style>
    /* Base and Background */
    body, .main {
        background-color: #1e1e1e !important;
        color: #c7d0d8 !important;
        font-family: 'Roboto', sans-serif !important;
    }
    /* Header Bar */
    .header-bar {
        background: linear-gradient(90deg, #212121, #2c3e50);
        padding: 1rem 2rem;
        color: #00aaff;
        font-weight: 700;
        font-size: 1.8rem;
        letter-spacing: 0.1em;
        border-bottom: 1px solid #444;
        user-select: none;
        box-shadow: 0 4px 8px #000000aa;
    }
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #292929 !important;
        color: #abb2bf !important;
        font-weight: 600 !important;
        border-right: 1px solid #444;
        padding-top: 2rem;
        user-select: none;
    }
    [data-testid="stSidebar"] h2 {
        color: #00aaff !important;
        font-weight: 900 !important;
        letter-spacing: 0.12em;
        font-size: 1.2rem !important;
        margin-bottom: 1.5rem !important;
    }
    [data-testid="stSidebar"] select {
        background-color: #1f1f1f !important;
        border: 1.5px solid #00aaff !important;
        color: #c7d0d8 !important;
        font-weight: 600 !important;
        padding: 0.4rem 1rem !important;
        border-radius: 6px !important;
        box-shadow: inset 0 0 6px #0077cc88 !important;
        transition: border-color 0.3s ease !important;
        user-select: none;
    }
    [data-testid="stSidebar"] select:hover {
        border-color: #0099ff !important;
    }
    [data-testid="stSidebar"] select:focus {
        outline: none !important;
        border-color: #00cfff !important;
        box-shadow: 0 0 10px #00cfffaa !important;
    }

    .container {
        max-width: 900px;
        margin: 2rem auto 4rem auto;
        background-color: #292929;
        border-radius: 12px;
        padding: 2rem 3rem;
        box-shadow:
            0 0 20px #000000aa,
            inset 0 0 12px #00446655;
        user-select: none;
    }

   
    .city-title {
        font-size: 2.8rem;
        font-weight: 900;
        color: #00aaff;
        text-transform: uppercase;
        letter-spacing: 0.2em;
        margin-bottom: 0.8rem;
        user-select: none;
    }
    .condition-text {
        font-size: 1.8rem;
        font-weight: 700;
        color: #a0cfff;
        text-transform: capitalize;
        margin-bottom: 1.5rem;
    }
    .temp-main {
        font-size: 5rem;
        font-weight: 900;
        color: #00cfff;
        user-select: none;
        margin: 0.2rem 0;
    }
    .temp-feels {
        font-size: 1.2rem;
        font-weight: 500;
        color: #7fb7cc;
        margin-bottom: 2rem;
    }

    
    .weather-layout {
        display: flex;
        gap: 3rem;
        flex-wrap: wrap;
        align-items: center;
        justify-content: center;
    }
    .icon-container {
        flex: 0 0 180px;
        text-align: center;
    }
    .icon-container img {
        width: 180px;
        border-radius: 12px;
        filter: drop-shadow(0 0 8px #00aaffaa);
        user-select: none;
    }


    .info-grid {
        flex: 1 1 500px;
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 1.4rem 3rem;
    }

            
    .info-box {
        background: linear-gradient(145deg, #1f2a38, #223447);
        border-radius: 12px;
        padding: 1.5rem 2rem;
        box-shadow:
            3px 3px 10px #15232b,
            -3px -3px 10px #2f4050;
        user-select: none;
        color: #b0d8ff;
    }
    .info-title {
        font-weight: 700;
        font-size: 1.1rem;
        margin-bottom: 0.7rem;
        color: #00aaff;
        letter-spacing: 0.05em;
        user-select: none;
    }
    .info-value {
        font-weight: 900;
        font-size: 1.8rem;
        user-select: none;
        color: #00cfff;
    }


    .progress-container {
        background: #223447;
        border-radius: 20px;
        overflow: hidden;
        height: 18px;
        width: 100%;
        box-shadow: inset 0 0 6px #005577aa;
        margin-top: 6px;
    }

    .progress-fill {
        height: 100%;
        border-radius: 20px;
        background: linear-gradient(90deg, #00aaff, #0077cc);
        box-shadow: 0 0 12px #00aaffaa;
        transition: width 0.5s ease-in-out;
    }


    .wind-arrow {
        display: inline-block;
        margin-left: 10px;
        width: 20px;
        height: 20px;
        border-left: 7px solid transparent;
        border-right: 7px solid transparent;
        border-bottom: 16px solid #00cfff;
        transform-origin: center;
        transition: transform 0.5s ease;
        filter: drop-shadow(0 0 3px #00aaffcc);
    }


    .sun-icon {
        vertical-align: middle;
        margin-right: 6px;
        filter: drop-shadow(0 0 5px #00aaffcc);
        width: 20px;
        height: 20px;
    }


    .footer {
        text-align: center;
        font-size: 0.85rem;
        color: #4488bb;
        letter-spacing: 0.1em;
        margin-top: 3rem;
        user-select: none;
    }
</style>
""", unsafe_allow_html=True)



def format_time(ts, tz_str="UTC"):
    tz = pytz.timezone(tz_str)
    dt = datetime.utcfromtimestamp(ts).replace(tzinfo=pytz.utc).astimezone(tz)
    return dt.strftime("%H:%M")

def wind_direction(deg):
    dirs = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW']
    ix = round(deg / 45) % 8
    return dirs[ix]

def uv_color(uv):
    if uv <= 2:
        return "#4cb1ff"
    elif uv <= 5:
        return "#3399ff"
    elif uv <= 7:
        return "#007acc"
    elif uv <= 10:
        return "#005f99"
    else:
        return "#003f66"



st.sidebar.markdown("## Select City")
city = st.sidebar.selectbox("", sorted(df['city'].unique()))



if city:
    data = df[df['city'] == city].iloc[0]

    
    feels_like = round(data["temperature"] - random.uniform(0, 3), 1)
    pressure_vals = np.array([random.randint(990, 1030) for _ in range(7)])
    pressure_trend = "▲" if pressure_vals[-1] > pressure_vals[0] else "▼"
    pressure_color = "#00cfff" if pressure_trend == "▲" else "#cc5555"

    dew_point = round(data["temperature"] - ((100 - data["humidity"]) / 5), 1)
    visibility_km = random.randint(8, 15)
    uv_index = random.randint(0, 11)

    sunrise_unix = 1665243600  
    sunset_unix = 1665282000   
    timezone = "Europe/Paris"

    wind_deg = random.randint(0, 360)
    wind_dir = wind_direction(wind_deg)

    air_quality_index = random.randint(0, 150)
    if air_quality_index <= 50:
        air_quality_desc = "Good"
        air_quality_color = "#00cfff"
    elif air_quality_index <= 100:
        air_quality_desc = "Moderate"
        air_quality_color = "#ffbf00"
    else:
        air_quality_desc = "Unhealthy"
        air_quality_color = "#ff5555"

    last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    

    st.markdown('<div class="header-bar">🌐 ADVANCED WEATHER DASHBOARD</div>', unsafe_allow_html=True)

    st.markdown('<div class="container">', unsafe_allow_html=True)

    st.markdown(f'<div class="city-title">{data["city"].upper()}, {data["country"].upper()}</div>', unsafe_allow_html=True)

    st.markdown(f'<div class="condition-text">{data["condition"].capitalize()}</div>', unsafe_allow_html=True)

    
    col_icon, col_info = st.columns([1, 2])

    with col_icon:
        icon_url = f"http://openweathermap.org/img/wn/{data['icon']}@4x.png"
        st.markdown(f'<div class="icon-container"><img src="{icon_url}" alt="weather icon"/></div>', unsafe_allow_html=True)
        st.markdown(f'<div style="text-align:center; margin-top:0.4rem; font-weight:600; color:#7fb7cc;">Feels like {feels_like} °C</div>', unsafe_allow_html=True)

    with col_info:
        st.markdown('<div class="temp-main">{:.1f} °C</div>'.format(data["temperature"]), unsafe_allow_html=True)

        st.markdown('<div class="info-grid">', unsafe_allow_html=True)

        st.markdown(f'''
        <div class="info-box" title="Humidity is the amount of water vapor in the air">
            <div class="info-title">Humidity</div>
            <div class="info-value">{data["humidity"]}%</div>
        </div>
        ''' , unsafe_allow_html=True)

        st.markdown(f'''
        <div class="info-box" title="Wind speed and direction">
            <div class="info-title">Wind</div>
            <div class="info-value">{data["wind_speed"]} m/s <span class="wind-arrow" style="transform: rotate({wind_deg}deg);"></span></div>
            <small style="color:#7fb7cc;">{wind_dir}</small>
        </div>
        ''' , unsafe_allow_html=True)

        st.markdown(f'''
        <div class="info-box" title="Dew point temperature">
            <div class="info-title">Dew Point</div>
            <div class="info-value">{dew_point} °C</div>
        </div>
        ''' , unsafe_allow_html=True)

        st.markdown(f'''
        <div class="info-box" title="Air pressure trend over last 7 days">
            <div class="info-title">Pressure</div>
            <div class="info-value" style="color:{pressure_color}">{pressure_vals[-1]} hPa {pressure_trend}</div>
        </div>
        ''' , unsafe_allow_html=True)

        st.markdown(f'''
        <div class="info-box" title="Visibility distance in kilometers">
            <div class="info-title">Visibility</div>
            <div class="info-value">{visibility_km} km</div>
        </div>
        ''' , unsafe_allow_html=True)

        
        uv_bar_width = (uv_index / 11) * 100
        uv_bar_color = uv_color(uv_index)
        st.markdown(f'''
        <div class="info-box" title="UV Index (0=Low, 11+ = Extreme)">
            <div class="info-title">UV Index</div>
            <div class="info-value">{uv_index}</div>
            <div class="progress-container">
                <div class="progress-fill" style="width: {uv_bar_width}%; background-color: {uv_bar_color};"></div>
            </div>
        </div>
        ''', unsafe_allow_html=True)

        
        st.markdown(f'''
        <div class="info-box" title="Air Quality Index (lower is better)">
            <div class="info-title">Air Quality</div>
            <div class="info-value" style="color:{air_quality_color};">{air_quality_desc} ({air_quality_index})</div>
        </div>
        ''', unsafe_allow_html=True)

        
        sunrise_time = format_time(sunrise_unix, timezone)
        sunset_time = format_time(sunset_unix, timezone)

        st.markdown(f'''
        <div class="info-box" title="Sunrise and Sunset times">
            <div class="info-title">Sunrise / Sunset</div>
            <div style="display:flex; align-items:center; gap:10px;">
                <img class="sun-icon" src="https://img.icons8.com/ios-filled/50/00aaff/sunrise.png" alt="sunrise"/>
                <span>{sunrise_time}</span>
                <img class="sun-icon" src="https://img.icons8.com/ios-filled/50/00aaff/sunset.png" alt="sunset"/>
                <span>{sunset_time}</span>
            </div>
        </div>
        ''', unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    
    st.markdown('<div class="footer">© 2025 Weather Dashboard by QAMIL MAZREKU</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

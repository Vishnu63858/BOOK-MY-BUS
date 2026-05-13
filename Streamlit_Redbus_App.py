# Importing libraries
# import pyodbc
# import pandas as pd
# import streamlit as st
# from streamlit_option_menu import option_menu
# # Streamlit page setup with wide layout
# st.set_page_config(page_title="🚌 OnlineBus - Redbus Scraper", layout="wide")
# # SQL SERVER CONNECTION
# def get_connection():
#     conn = pyodbc.connect(
#         "DRIVER={ODBC Driver 17 for SQL Server};"
#         "SERVER=DESKTOP-1I3UNQC;"
#         "DATABASE=RED_BUS_PROJECT;"
#         "Trusted_Connection=yes;"
#     )
#     return conn
# # LOAD DATA FROM SQL SERVER
# def load_data():
#     conn = get_connection()

#     query = "SELECT * FROM Bus_Details"

#     df = pd.read_sql(query, conn)

#     conn.close()

#     return df

# # Custom CSS for enhanced styling
# st.markdown("""
#     <style>
#     /* Background and font settings */
#     body {
#         background-color: #1E1E1E;
#         color: white;
#     }
    
#     /* Title Style */
#     h1, h2, h3, h4 {
#         font-family: 'Roboto', sans-serif;
#         color: #E07C24;
#     }
    
#     /* Custom Button Styling */
#     .stButton button {
#         background-color: #E07C24;
#         color: white;
#         font-size: 18px;
#         font-weight: bold;
#         border-radius: 10px;
#         padding: 10px 20px;
#     }
    
#     /* Custom Container Boxes */
#     .info-card {
#         background: linear-gradient(120deg, #304352, #d7d2cc);
#         border-radius: 15px;
#         padding: 20px;
#         color: white;
#         margin-bottom: 20px;
#     }
    
#     /* Styling for DataFrames */
#     .stDataFrame {
#         border-radius: 10px;
#         overflow: hidden;
#     }
    
#     </style>
# """, unsafe_allow_html=True)

# # Load bus route lists from CSV files
# import os
# import pandas as pd
# DATA_DIR = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files"
# def load_bus_routes():
#     bus_routes = {
#         "Kerala": pd.read_csv(os.path.join(DATA_DIR, "df_klrtc.csv"))["Route_Name"].tolist(),
#         "Andhra Pradesh": pd.read_csv(os.path.join(DATA_DIR, "df_apsrtc.csv"))["Route_Name"].tolist(),
#         "Bihar": pd.read_csv(os.path.join(DATA_DIR, "df_bsrtc.csv"))["Route_Name"].tolist(),
#         "Jammu and Kashmir": pd.read_csv(os.path.join(DATA_DIR, "df_jksrtc.csv"))["Route_Name"].tolist(),
#         "Rajasthan": pd.read_csv(os.path.join(DATA_DIR, "df_rsrtc.csv"))["Route_Name"].tolist(),
#         "South Bengal": pd.read_csv(os.path.join(DATA_DIR, "df_sbstc.csv"))["Route_Name"].tolist(),
#         "Himachal": pd.read_csv(os.path.join(DATA_DIR, "df_hrtc.csv"))["Route_Name"].tolist(),
#         "Patiala": pd.read_csv(os.path.join(DATA_DIR, "df_pepsu.csv"))["Route_Name"].tolist(),
#         "Uttar Pradesh": pd.read_csv(os.path.join(DATA_DIR, "df_upsrtc.csv"))["Route_Name"].tolist(),
#         "Kadamba": pd.read_csv(os.path.join(DATA_DIR, "df_ktcl.csv"))["Route_Name"].tolist(),
#         "Chandigarh": pd.read_csv(os.path.join(DATA_DIR, "df_cturtc.csv"))["Route_Name"].tolist(),
#         "North Bengal": pd.read_csv(os.path.join(DATA_DIR, "df_nbstc.csv"))["Route_Name"].tolist(),
#     }
#     return bus_routes


# bus_routes = load_bus_routes()

# # Create a sidebar for the menu
# with st.sidebar:
#     web = option_menu(
#         menu_title="🚌 OnlineBus",
#         options=["Home", "States and Routes"],
#         icons=["house", "info-circle"],
#         menu_icon="cast",
#         default_index=0,
#         orientation="vertical",
#         styles={
#             "container": {"padding": "5px", "background-color": "black"},
#             "icon": {"font-size": "20px"},
#             "nav-link": {
#                 "font-size": "16px",
#                 "text-align": "left",
#                 "margin": "0px",
#                 "color": "black",
#                 "padding": "10px",
#                 "border-radius": "10px",
#                 "background-color": "rgba(255, 255, 255, 0.6)",
#             },
#             "nav-link-selected": {"background-color": "red", "color": "white"},
#         }
#     )

# # Home Page Design
# if web == "Home":
#     st.image("D:\\Python files\\Red_bus_project-Projects\\App_Sample_files\\App_Home_page.png", width=200)
#     st.title("Redbus Data Scraping with Selenium & Dynamic Filtering")
    
#     # Create a banner
#     st.markdown(
#         """
#         <div class="info-card">
#         <h2 style="text-align:center;"> Revolutionizing Transportation Data </h2>
#         <p style="font-size:18px;"> This project provides comprehensive solutions for collecting, analyzing, and visualizing bus travel data.
#         Utilizing Selenium for automated data extraction from Redbus, the system helps streamline operations and drive data-driven decisions.</p>
#         </div>
#         """, unsafe_allow_html=True)
    
#     # Skillset Section
#     st.subheader("🚀 Key Skills")
#     st.markdown(
#         """
#         - Selenium: Automating web scraping.
#         - Pandas: For data manipulation and analysis.
#         - SQLserver: Efficient database integration.
#         - Streamlit: For building interactive applications.
#         """
#     )

# # States and Routes Page Design
# if web == "States and Routes":
#     st.title("Explore Bus Routes and Filter Options")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         S = st.selectbox("Lists of States", list(bus_routes.keys()), index=0)
    
#     with col2:
#         select_type = st.radio("Choose bus type", ("Sleeper", "Semi-Sleeper", "Others"))

#     # Fare and Time selection
#     select_fare = st.radio("Choose fare range", ("₹50-1000", "₹1000-2000", "₹2000 and above"))
#     TIME = st.time_input("Select Departure Time")

#     selected_route = st.selectbox("List of Routes", bus_routes[S])

#     # Query Function with Try/Except Block
#     def type_and_fare(bus_type, fare_range, route_name):
#         try:
#             conn = mysql.connector.connect(host="localhost", user="root", password="", database="red_bus_project")
#             my_cursor = conn.cursor()

#             # Define fare range based on selection
#             fare_min, fare_max = (50, 1000) if fare_range == "₹50-1000" else (1000, 2000) if fare_range == "₹1000-2000" else (2000, 100000)

#             # Define bus type condition
#             bus_type_condition = {
#                 "Sleeper": "Bus_type LIKE '%Sleeper%'",
#                 "Semi-Sleeper": "Bus_type LIKE '%A/c Semi Sleeper%'",
#                 "Others": "Bus_type NOT LIKE '%Sleeper%' AND Bus_type NOT LIKE '%Semi-Sleeper%'",
#             }[bus_type]

#             query = f'''
#                 SELECT * FROM bus_details 
#                 WHERE Price BETWEEN {fare_min} AND {fare_max}
#                 AND Route_Name = "{route_name}"
#                 AND {bus_type_condition} 
#                 AND Departing_Time >= '{TIME}'
#                 ORDER BY Price, Departing_Time DESC
#             '''
            
#             my_cursor.execute(query)
#             out = my_cursor.fetchall()
            
#             # Check if there are results
#             if not out:
#                 return pd.DataFrame()  # Return empty DataFrame if no results

#             # Dynamically retrieve column names
#             columns_names = [desc[0] for desc in my_cursor.description]

#             conn.close()

#             # Create DataFrame with dynamic column names
#             df = pd.DataFrame(out, columns=columns_names)
#             return df

#         except mysql.connector.Error as e:
#             st.error(f"Database error: {str(e)}")
#             return pd.DataFrame()  # Return empty DataFrame on error

#     # Display filtered results in a table
#     df_result = type_and_fare(select_type, select_fare, selected_route)
    
#     if not df_result.empty:
#         st.dataframe(df_result.style.set_properties(**{'background-color': '#2E2E2E', 'color': 'white'}), height=400)
#     else:
#         st.warning("No data available for the selected filters!")



import streamlit as st
import pandas as pd
import pyodbc
from streamlit_option_menu import option_menu
import os

# =========================
# PAGE CONFIG (ONLY ONCE)
# =========================
st.set_page_config(page_title="🚌 Redbus Dashboard", layout="wide")

# =========================
# DB CONNECTION (SQL SERVER)
# =========================
def get_connection():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=DESKTOP-1I3UNQC;"
        "DATABASE=RED_BUS_PROJECT;"
        "Trusted_Connection=yes;"
    )

# =========================
# LOAD DATA FROM SQL SERVER
# =========================
@st.cache_data
def load_data():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM Bus_Details", conn)
    conn.close()
    return df

df = load_data()

# =========================
# LOAD ROUTES FROM CSV
# =========================
DATA_DIR = r"D:\Python files\Red_bus_project-Projects\Bus_Details_csv_files"

def load_bus_routes():
    return {
        "Kerala": pd.read_csv(os.path.join(DATA_DIR, "df_klrtc.csv"))["Route_Name"].dropna().tolist(),
        "Andhra Pradesh": pd.read_csv(os.path.join(DATA_DIR, "df_apsrtc.csv"))["Route_Name"].dropna().tolist(),
        "Bihar": pd.read_csv(os.path.join(DATA_DIR, "df_bsrtc.csv"))["Route_Name"].dropna().tolist(),
        "Jammu & Kashmir": pd.read_csv(os.path.join(DATA_DIR, "df_jksrtc.csv"))["Route_Name"].dropna().tolist(),
        "Rajasthan": pd.read_csv(os.path.join(DATA_DIR, "df_rsrtc.csv"))["Route_Name"].dropna().tolist(),
        "South Bengal": pd.read_csv(os.path.join(DATA_DIR, "df_sbstc.csv"))["Route_Name"].dropna().tolist(),
        "Himachal": pd.read_csv(os.path.join(DATA_DIR, "df_hrtc.csv"))["Route_Name"].dropna().tolist(),
        "Uttar Pradesh": pd.read_csv(os.path.join(DATA_DIR, "df_upsrtc.csv"))["Route_Name"].dropna().tolist(),
    }

bus_routes = load_bus_routes()

# =========================
# SIDEBAR MENU
# =========================
with st.sidebar:
    web = option_menu(
        "🚌 OnlineBus",
        ["Home", "States and Routes"],
        icons=["house", "search"],
        default_index=0
    )

# =========================
# HOME PAGE (FIXED)
# =========================
# =========================
# HOME PAGE
# =========================
if web == "Home":

    st.markdown("""
    <style>

    .stApp {
        background-image: url("https://images.unsplash.com/photo-1544620347-c4fd4a3d5957");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    .bus-name {
        text-align: center;
        font-size: 65px;
        font-weight: bold;
        color: #FFD700;
        margin-top: 250px;
        text-shadow:
            3px 3px 10px black,
            0px 0px 25px #ff0000;
        font-family: Arial Black;
    }

    .sub-text {
        text-align: center;
        font-size: 28px;
        color: white;
        font-weight: bold;
        text-shadow: 2px 2px 8px black;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="bus-name">🚌 BOOK MY BUS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-text">Luxury Bus Bookings & Travel Services</div>',
        unsafe_allow_html=True
    )


# =========================
# STATES & ROUTES PAGE
# =========================
elif web == "States and Routes":

    st.markdown("""
    <style>

    .stApp {
        background-image: url("https://images.unsplash.com/photo-1544620347-c4fd4a3d5957");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }

    .main-container {
        background: rgba(0,0,0,0.60);
        padding: 35px;
        border-radius: 30px;
        margin-top: 20px;
        box-shadow: 0px 10px 35px rgba(255,255,255,0.2);
    }

    .title-style {
        text-align: center;
        font-size: 55px;
        font-weight: bold;
        font-family: Arial Black;
        background: linear-gradient(
            90deg,
            #FFD700,
            #FF4B2B,
            #FF00FF,
            #00FFFF,
            #FFD700
        );
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .filter-box {
        background: linear-gradient(
            135deg,
            rgba(255,0,150,0.25),
            rgba(0,191,255,0.25),
            rgba(255,215,0,0.25),
            rgba(0,255,127,0.25)
        );

        backdrop-filter: blur(15px);
        padding: 30px;
        border-radius: 30px;

        box-shadow:
            0px 8px 25px rgba(255,0,150,0.4),
            0px 8px 25px rgba(0,191,255,0.4);

        border: 2px solid rgba(255,255,255,0.25);
    }

    .result-box {
        background: rgba(255,255,255,0.95);
        padding: 25px;
        border-radius: 25px;
        margin-top: 25px;
    }

    label {
        color: #FFD700 !important;
        font-size: 18px !important;
        font-weight: bold !important;
    }

    </style>
    """, unsafe_allow_html=True)

    # Title
    st.markdown(
        '<p class="title-style">🚌 BOOK MY BUS</p>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        state = st.selectbox(
            "🌍 Select State",
            list(bus_routes.keys())
        )

    with col2:
        bus_type = st.radio(
            "🚌 Bus Type",
            ["Sleeper", "Semi-Sleeper", "Others"]
        )

    fare_range = st.radio(
        "💰 Fare Range",
        ["₹50-₹1000", "₹1000-₹2000", "₹2000+"]
    )

    TIME = st.time_input(
        "⏰ Departure Time"
    )

    selected_route = st.selectbox(
        "📍 Select Route",
        bus_routes[state]
    )

    st.markdown('</div>', unsafe_allow_html=True)

    # =========================
    # FILTER FUNCTION
    # =========================
    def type_and_fare(
        bus_type,
        fare_range,
        route_name
    ):

        conn = get_connection()

        if fare_range == "₹50-₹1000":
            min_fare, max_fare = 50, 1000
        elif fare_range == "₹1000-₹2000":
            min_fare, max_fare = 1000, 2000
        else:
            min_fare, max_fare = 2000, 100000

        if bus_type == "Sleeper":
            condition = "Bus_Type LIKE '%Sleeper%'"
        elif bus_type == "Semi-Sleeper":
            condition = "Bus_Type LIKE '%Semi%'"
        else:
            condition = "Bus_Type NOT LIKE '%Sleeper%'"

        query = f"""
            SELECT *
            FROM Bus_Details
            WHERE Route_Name = ?
            AND Price BETWEEN {min_fare} AND {max_fare}
            AND {condition}
            ORDER BY Price ASC
        """

        df_result = pd.read_sql(
            query,
            conn,
            params=[route_name]
        )

        conn.close()

        return df_result

    # Result
    result_df = type_and_fare(
        bus_type,
        fare_range,
        selected_route
    )
    if not result_df.empty:
        # st.success(
        #     "✅ Bus Routes Found Successfully"
        # )

        st.dataframe(
            result_df,
            use_container_width=True
        )

    else:
        st.warning(
            "⚠️ No buses found!"
        )

    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
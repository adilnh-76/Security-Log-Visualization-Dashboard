import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------
# CREATE CHARTS FOLDER
# -----------------------------

os.makedirs("charts", exist_ok=True)

# -----------------------------
# LOAD DATA
# -----------------------------

df = pd.read_csv("login_logs.csv")

# Convert login_time to datetime
df['login_time'] = pd.to_datetime(df['login_time'])

# Create hour column
df['hour'] = df['login_time'].dt.hour

print(df.head())

# ---------------------------------
# LOGIN STATUS COUNT
# ---------------------------------

status_count = df['status'].value_counts()

print("\nLogin Status Count:")
print(status_count)

plt.figure(figsize=(8,5))

status_count.plot(kind='bar')

plt.title("Login Status Count")
plt.xlabel("Status")
plt.ylabel("Count")

plt.tight_layout()

# SAVE IMAGE
plt.savefig("charts/login_status_count.png")

plt.show()

# ---------------------------------
# MOST ACTIVE USERS
# ---------------------------------

user_activity = df['username'].value_counts()

print("\nMost Active Users:")
print(user_activity.head(10))

plt.figure(figsize=(10,5))

user_activity.head(10).plot(kind='bar')

plt.title("Top 10 Active Users")
plt.xlabel("Username")
plt.ylabel("Login Count")

plt.tight_layout()

# SAVE IMAGE
plt.savefig("charts/top_active_users.png")

plt.show()

# ---------------------------------
# FAILED LOGIN USERS
# ---------------------------------

failed = df[df['status'] == 'FAILED']

failed_users = failed['username'].value_counts()

print("\nFailed Login Attempts:")
print(failed_users)

plt.figure(figsize=(8,5))

failed_users.plot(kind='bar')

plt.title("Failed Login Attempts")
plt.xlabel("Username")
plt.ylabel("Failed Attempts")

plt.tight_layout()

# SAVE IMAGE
plt.savefig("charts/failed_login_attempts.png")

plt.show()

# ---------------------------------
# LOGIN ACTIVITY BY HOUR
# ---------------------------------

hour_activity = df['hour'].value_counts().sort_index()

print("\nLogin Activity By Hour:")
print(hour_activity)

plt.figure(figsize=(10,5))

hour_activity.plot(kind='line', marker='o')

plt.title("Login Activity By Hour")
plt.xlabel("Hour")
plt.ylabel("Number of Logins")

plt.grid(True)

plt.tight_layout()

# SAVE IMAGE
plt.savefig("charts/login_activity_by_hour.png")

plt.show()

# ---------------------------------
# LATE NIGHT LOGINS
# ---------------------------------

late_night = df[(df['hour'] >= 0) & (df['hour'] <= 5)]

print("\nLate Night Logins:")
print(late_night)
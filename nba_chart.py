import matplotlib.pyplot as plt
import pandas as pd

# --- Sample NBA data (you can replace with a real CSV later) ---
data = {
    "Player": ["LeBron James", "Stephen Curry", "Giannis Antetokounmpo", "Luka Doncic", "Jayson Tatum"],
    "PointsPerGame": [27.5, 29.1, 30.2, 32.4, 28.3],
    "AssistsPerGame": [7.2, 6.3, 5.4, 8.1, 4.4]
}

df = pd.DataFrame(data)

# --- Scatter plot: Points vs Assists ---
plt.figure(figsize=(7,5))
plt.scatter(df["AssistsPerGame"], df["PointsPerGame"], color="blue")

# Add labels
for i, player in enumerate(df["Player"]):
    plt.text(df["AssistsPerGame"][i] + 0.1, df["PointsPerGame"][i], player, fontsize=8)

plt.title("NBA Players: Points vs Assists")
plt.xlabel("Assists Per Game")
plt.ylabel("Points Per Game")

# Save chart as PNG
plt.savefig("nba_chart.png", dpi=150, bbox_inches="tight")
plt.show()

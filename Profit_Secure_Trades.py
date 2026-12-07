import pandas as pd
import matplotlib.pyplot as plt
pd.set_option("display.colheader_justify", "center")


#1.DATA VALIDATION

df=pd.read_csv("Trading_History_Profit_Secure_Bot.csv", header=5)

new_df=df.iloc[1:282].copy()
new_df=new_df.rename(columns={
    "Positions": "Open_Time",
    "Unnamed: 1": "Trade_ID",
    "Unnamed: 2": "Pair",
    "Unnamed: 3": "Position",
    "Unnamed: 4": "Lot_Size",
    "Unnamed: 5": "Entry_Price",
    "Unnamed: 6": "SL",
    "Unnamed: 7": "TP",
    "Unnamed: 8": "Close_Time",
    "Unnamed: 9": "Close_Price",
    "Unnamed: 10": "Commission",
    "Unnamed: 11": "Swap",
    "Unnamed: 12": "Profit",
    "Unnamed: 13": "surplus1",
    "Unnamed: 14": "surplus2"
})
new_df=new_df.drop(columns=["TP", "Commission", "surplus1", "surplus2"])

def show_table(new_df):
    print(new_df.to_string(index=False, justify="center", col_space=12))


#2.CLEANING DATA

numeric_cols=["Lot_Size", "Entry_Price", "SL", "Swap", "Profit"]
for col in numeric_cols:
    new_df[col] = pd.to_numeric(new_df[col].str.replace(r"\s+", "", regex=True), errors="coerce")

print(new_df[numeric_cols].to_string())
new_df.info()

#converting column open_time/close_time to datetime64
new_df["Open_Time"]= pd.to_datetime(new_df["Open_Time"], format="mixed")
new_df["Close_Time"]= pd.to_datetime(new_df["Close_Time"], format="mixed")
print(new_df.to_string())
new_df.info()

#converting column Close_Price from str to float
new_df["Close_Price"] = pd.to_numeric(
    new_df["Close_Price"],
    errors="coerce"
)
new_df.info()

#removing duplicates
print(new_df.duplicated().sum())
print(new_df["Trade_ID"].duplicated().sum())


#3.EXPLORATORY DATA ANALYSIS (EDA)

#average profit
x=new_df["Profit"].mean()

print(f"{x:.2f}")

#median
x=new_df["Profit"].median()
print(x)
print((new_df["Profit"] == 0).sum()) #number of break-even trades

#number of winning trades
print((new_df["Profit"]>0).sum())

#number of losing trade
print((new_df["Profit"]<0).sum())

#win rate %
winning_trades = (new_df["Profit"] > 0).sum()
total_trades = new_df.shape[0]

win_rate = winning_trades / total_trades * 100

print(f"{win_rate:.2f}%")

#gross profit
gross_profit = new_df.loc[new_df["Profit"] > 0, "Profit"].sum()
print(f"{gross_profit:.2f}")

#gross loss
gross_loss = abs(new_df.loc[new_df["Profit"] < 0, "Profit"].sum())
print(f"{gross_loss:.2f}")

#net profit
net_profit = gross_profit - gross_loss
print(f"{net_profit:.2f}")

#average win
total = new_df.loc[new_df["Profit"]>0, "Profit"].mean()
print(f"{total:.2f}")

#average loss
total = new_df.loc[new_df["Profit"]<0, "Profit"].mean()
print(f"{total:.2f}")

#largest winning trade
total = new_df.loc[new_df["Profit"]>0, "Profit"].max()
print(f"{total:.2f}")

#largest losing trade
total = new_df.loc[new_df["Profit"]<0, "Profit"].min()
print(f"{total:.2f}")

#profit factor
profit_factor = gross_profit / gross_loss
print(f"{profit_factor:.2f}")

#pair analysis
#1.number of trades per pair
pairs=new_df["Pair"].value_counts()
print(pairs)

#2.net profit per pair
net_profit=new_df.loc[new_df["Pair"] == "AUDUSD", "Profit"].sum()
print(f"AUDUSD_Profit={net_profit:.2f}")

net_profit=new_df.loc[new_df["Pair"] == "USDJPY", "Profit"].sum()
print(f"USDJPY_Profit={net_profit:.2f}")

net_profit=new_df.loc[new_df["Pair"] == "USDCAD", "Profit"].sum()
print(f"USDCAD_Profit={net_profit:.2f}")

net_profit=new_df.loc[new_df["Pair"] == "EURUSD", "Profit"].sum()
print(f"EURUSD_Profit={net_profit:.2f}")

net_profit=new_df.loc[new_df["Pair"] == "EURCAD", "Profit"].sum()
print(f"EURCAD_Profit={net_profit:.2f}")

net_profit=new_df.loc[new_df["Pair"] == "EURGBP", "Profit"].sum()
print(f"EURGBP_Profit={net_profit:.2f}")


#Visualization-Profit per Currency Pair
pair_labels = ["AUDUSD", "USDJPY", "USDCAD", "EURUSD", "EURCAD", "EURGBP"]

pair_net_profit = [
    new_df.loc[new_df["Pair"] == "AUDUSD", "Profit"].sum(),
    new_df.loc[new_df["Pair"] == "USDJPY", "Profit"].sum(),
    new_df.loc[new_df["Pair"] == "USDCAD", "Profit"].sum(),
    new_df.loc[new_df["Pair"] == "EURUSD", "Profit"].sum(),
    new_df.loc[new_df["Pair"] == "EURCAD", "Profit"].sum(),
    new_df.loc[new_df["Pair"] == "EURGBP", "Profit"].sum()
]

plt.bar(pair_labels, pair_net_profit)

plt.axhline(y=0)
plt.title("Net Profit per Currency Pair")
plt.xlabel("Currency Pair")
plt.ylabel("Net Profit")

plt.tight_layout()
plt.savefig("visualizations/profit_per_pair.png", dpi=300)
plt.show()

#Visualization-Winning, Losing and Break-Even Trades
trade_results = ["Winning Trades", "Losing Trades", "Break-Even Trades"]
trade_counts = [74, 97, 110]

plt.bar(trade_results, trade_counts)

plt.title("Distribution of Trade Results")
plt.xlabel("Trade Result")
plt.ylabel("Number of Trades")

plt.tight_layout()
plt.savefig("visualizations/trade_results.png", dpi=300)
plt.show()


#Visualization-Profit Distribution
plt.hist(new_df["Profit"], bins=20)

plt.title("Distribution of Trade Profit")
plt.xlabel("Profit")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("visualizations/profit_distribution.png", dpi=300)
plt.show()






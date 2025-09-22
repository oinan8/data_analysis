import matplotlib.pyplot as plt
import pandas as pd

collection_dates = ['9-15', '9-8', '9-2', '8-25', '8-18']
while True:
    user_date = input("How many previous weeks of data do you want? (Type an int, or ALL) ")
    if user_date == "ALL":
        break
    try:
        user_date = int(user_date)
        if user_date <= len(collection_dates):
            break

    except:
        continue

while(True):
    board = input("Board: ")
    if board in ['KMM1', 'KMM2', 'KMM3', 'KMM4']:
        break

pcb_sheet_names = [f"{board}_pcb_{x}.xlsx" for x in collection_dates]
teros_sheet_names = [f"{board}_teros_{x}.xlsx" for x in collection_dates]
pcb_df = pd.DataFrame()
teros_df = pd.DataFrame()

if user_date == 'ALL':
    user_date = len(collection_dates)

for x in range(user_date):
    pcb_df = pd.concat([pcb_df, pd.read_excel(f"data/{pcb_sheet_names[x]}")], ignore_index=True)
    teros_df = pd.concat([teros_df, pd.read_excel(f"data/{teros_sheet_names[x]}")], ignore_index=True)



cell_names = pd.read_excel("C:\\Users\\omerm\\OneDrive - Georgia Institute of Technology\\Ka Moamoa Lab\\SMFCs\\Reference Materials\\Boards.xlsx")
cell_names = cell_names[board]
waterlogged = pd.read_excel("C:\\Users\\omerm\\OneDrive - Georgia Institute of Technology\\Ka Moamoa Lab\\SMFCs\\Reference Materials\\Waterlogged.xlsx")
flooded_cells = ['Mehmet', 'Suleyman', 'Lanai', 'Oahu', 'Maui']

print(pcb_df)
print(teros_df)


fig, ax1 = plt.subplots(figsize=(8, 5))

# Plot PCB voltages on the first y-axis
ax1.plot(pcb_df.iloc[:, 0], pcb_df.iloc[:, 1], label=cell_names[0])
ax1.plot(pcb_df.iloc[:, 0], pcb_df.iloc[:, 2], label=cell_names[1])
ax1.plot(pcb_df.iloc[:, 0], pcb_df.iloc[:, 3], label=cell_names[2])
if board == 'KMM1':
    ax1.plot(pcb_df.iloc[:, 0], pcb_df.iloc[:, 4], label=cell_names[3])

ax1.set_xlabel(pcb_df.columns[0])  # x-axis label
ax1.set_ylabel("Voltage")
ax1.set_title("Timestamp x Cell Voltages")
ax1.grid(True)


# Apply board-specific y-limits

#if board == 'KMM1':
#    ax1.set_ylim(-0.5, 0.5)
#elif board == 'KMM2':
#    ax1.set_ylim(-0.2, 0.5)
#elif board == 'KMM3':
#    ax1.set_ylim(-0.1, 0.25)
#else:
#    ax1.set_ylim(-0.1, 0.2)



# Create secondary y-axis for Teros VWC
ax2 = ax1.twinx()
ax2.plot(teros_df['Timestamp'], teros_df['vwc'], color='purple', linestyle='--', lw=0.5, label='Teros VWC')
ax2.set_ylabel("VWC")

# Collect handles and labels from both axes
handles1, labels1 = ax1.get_legend_handles_labels()
handles2, labels2 = ax2.get_legend_handles_labels()

# Combine handles and labels
combined_handles = handles1 + handles2
combined_labels = labels1 + labels2

# Create a single legend using the combined handles and labels
legend_texts = ax1.legend(combined_handles, combined_labels, loc='upper right').get_texts()
for text in legend_texts:
    if text.get_text() in flooded_cells:
        text.set_color('red')

for x in waterlogged['Datetime']:
    plt.axvline(x=x, color='black', linestyle='--', lw=2)

plt.xlim(min(pcb_df['Timestamp'].tolist()), max(pcb_df['Timestamp'].tolist()))

plt.show()

import pandas as pd
import matplotlib.pyplot as plt
# Set a specific font (with a generic fallback)
plt.rcParams["font.family"] = ["Arial", "sans-serif"]
plt.rcParams["font.size"] = 12
# 1. Load the Excel file (reads the first sheet by default)
df = pd.read_excel(r'C:\Users\clpo1571\OneDrive - UCB-O365\Desktop\shanestrain.xlsx')

# 2. Create the plot (change 'line' to 'bar' or 'scatter' if needed)
df.plot(x='Time', y='Strain', legend=False, kind='scatter', marker='o', title='Aluminum beam (1/8" thick) \nStressed Manually by Shane Morton')

# 3. Add labels and display
plt.xlabel('Time')
plt.ylabel('Strain ($\epsilon$)')
plt.grid(True)
plt.tight_layout()
plt.savefig(r'C:\Users\clpo1571\OneDrive - UCB-O365\Desktop\shanestrain.png')
plt.show()

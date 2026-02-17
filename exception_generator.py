import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Create 50 shipments
data = {
    'Shipment_ID': [f'AWB{7000+i}' for i in range(50)],
    'Status': [np.random.choice(['In-Transit', 'Delivered', 'Pending', 'Canceled'], p=[0.6, 0.2, 0.1, 0.1]) for _ in range(50)],
    'Last_Update': [datetime.now() - timedelta(days=np.random.randint(0, 15)) for _ in range(50)],
    'Expected_Delivery': [datetime.now() - timedelta(days=np.random.randint(-5, 5)) for _ in range(50)],
    'Origin': [np.random.choice(['Delhi', 'Mumbai', 'Jammu', 'Bangalore']) for _ in range(50)]
}

df = pd.DataFrame(data)

# Logic to create "Exception Types"
def find_exception(row):
    if row['Status'] == 'Canceled':
        return 'Critical: Order Canceled'
    if row['Status'] != 'Delivered' and row['Last_Update'] < (datetime.now() - timedelta(days=5)):
        return 'Stale: No Update > 5 Days'
    if row['Status'] != 'Delivered' and row['Expected_Delivery'] < datetime.now():
        return 'Late: Past Expected Date'
    return 'Healthy'

df['Exception_Type'] = df.apply(find_exception, axis=1)
df.to_csv('Shipment_Exceptions.csv', index=False)
print("File 'Shipment_Exceptions.csv' created with exceptions!")
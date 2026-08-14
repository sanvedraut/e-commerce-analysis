import os
import urllib.request

# Define paths
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, 'data')
os.makedirs(data_dir, exist_ok=True)

csv_url = "https://raw.githubusercontent.com/alexeygrigorev/mlbookcamp-code/master/chapter-03-churn-prediction/WA_Fn-UseC_-Telco-Customer-Churn.csv"
output_path = os.path.join(data_dir, 'WA_Fn-UseC_-Telco-Customer-Churn.csv')
copy_path = os.path.join(data_dir, 'telco_churn.csv')

print(f"Downloading dataset from {csv_url}...")
try:
    urllib.request.urlretrieve(csv_url, output_path)
    print(f"Dataset downloaded successfully to {output_path}")
    
    # Save a copy as telco_churn.csv
    import shutil
    shutil.copy(output_path, copy_path)
    print(f"Dataset copy created at {copy_path}")
except Exception as e:
    print(f"Error downloading dataset: {e}")

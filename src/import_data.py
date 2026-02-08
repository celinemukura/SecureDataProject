# src/import_data.py

import pandas as pd
from cryptography.fernet import Fernet
import os

def run_import():
    # -----------------------------
    # (1)File paths relative to project root
    # -----------------------------
    raw_file = 'data/raw/patients.csv'          # input file
    processed_file = 'data/processed/patients_encrypted.csv'  # output file
    key_file = 'data/processed/encryption_key.key'            # encryption key file

    # Create processed folder if it doesn't exist
    os.makedirs('data/processed', exist_ok=True)

    # -----------------------------
    # (2) Load the CSV
    # -----------------------------
    if not os.path.exists(raw_file):
        raise FileNotFoundError(f"File not found: {raw_file}")
    
    df = pd.read_csv(raw_file)
    print(f" Loaded {raw_file} with {len(df)} rows.")

    # -----------------------------
    # (3) Encrypt sensitive column
    # -----------------------------
    key = Fernet.generate_key()        # Keep this safe if you need decryption
    cipher = Fernet(key)
    df['PatientID'] = df['PatientID'].apply(lambda x: cipher.encrypt(str(x).encode()).decode())
    print("✅ PatientID column encrypted.")

    # -----------------------------
    # (4)Save processed file and key
    # -----------------------------
    df.to_csv(processed_file, index=False)
    with open(key_file, 'wb') as f:
        f.write(key)

    print(f"✅ Processed file saved at {processed_file}")
    print(f"🔑 Encryption key saved at {key_file}")
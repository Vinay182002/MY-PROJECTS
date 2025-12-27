import pandas as pd

def clean_data(input_file, output_file):
    # Load dataset
    df = pd.read_csv(input_file)

    print("Original Shape:", df.shape)

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Remove duplicate rows
    df.drop_duplicates(inplace=True)

    # Handle missing values
    for col in df.select_dtypes(include=["float", "int"]).columns:
        df[col].fillna(df[col].mean(), inplace=True)

    for col in df.select_dtypes(include=["object"]).columns:
        df[col].fillna(df[col].mode()[0], inplace=True)

    # Save cleaned data
    df.to_csv(output_file, index=False)

    print("Cleaned Shape:", df.shape)
    print("Data cleaning completed successfully!")

if __name__ == "__main__":
    clean_data("raw_data.csv", "cleaned_data.csv")

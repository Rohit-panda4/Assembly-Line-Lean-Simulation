
import urllib.request
import os
import shutil

def download_file(url, folder='data'):
    """Download a file from a URL to a local folder using urllib."""
    if not os.path.exists(folder):
        os.makedirs(folder)
    
    local_filename = os.path.join(folder, url.split('/')[-1])
    
    # Use urllib to open the URL and copy the content to a local file
    with urllib.request.urlopen(url) as response, open(local_filename, 'wb') as out_file:
        shutil.copyfileobj(response, out_file)
        
    print(f"Downloaded {local_filename}")
    return local_filename

if __name__ == "__main__":
    # URLs for the SECOM dataset
    urls = [
        'https://archive.ics.uci.edu/ml/machine-learning-databases/secom/secom.data',
        'https://archive.ics.uci.edu/ml/machine-learning-databases/secom/secom_labels.data'
    ]

    for url in urls:
        download_file(url, folder='data')

    # Rename files for clarity
    try:
        os.rename('data/secom.data', 'data/secom_features.csv')
        os.rename('data/secom_labels.data', 'data/secom_labels.csv')
        print("\nFiles renamed to secom_features.csv and secom_labels.csv")
    except FileExistsError:
        print("\nFiles have already been renamed.")

    print("\nDataset downloaded successfully into the 'data' folder.")

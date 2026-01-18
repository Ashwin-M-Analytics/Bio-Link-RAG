import requests
import pandas as pd

def fetch_clinical_trials(query="cancer", max_results=50):
    # The official ClinicalTrials.gov v2 API endpoint
    url = f"https://clinicaltrials.gov/api/v2/studies?query.term={query}&pageSize={max_results}"
    
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        studies = data.get('studies', [])
        
        extracted_data = []
        for s in studies:
            protocol = s.get('protocolSection', {})
            identification = protocol.get('identificationModule', {})
            description = protocol.get('descriptionModule', {})
            status = protocol.get('statusModule', {})
            
            extracted_data.append({
                "NCTId": identification.get('nctId'),
                "Title": identification.get('briefTitle'),
                "Status": status.get('overallStatus'),
                "Summary": description.get('briefSummary', "No summary available.")
            })
        
        return pd.DataFrame(extracted_data)
    else:
        print(f"Error: {response.status_code}")
        return None

# Let's test it!
df = fetch_clinical_trials("immunotherapy", 20)
df.to_csv("trials_data.csv", index=False)
print("Saved 20 trials to trials_data.csv!")

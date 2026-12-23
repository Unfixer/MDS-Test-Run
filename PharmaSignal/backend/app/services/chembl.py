# endpoint pattern
from app.services.api_client import get_json
BASE_URL = "https://www.ebi.ac.uk/chembl/api/data/molecule/search.json"

def fetch_molecules(molecule_name):

    params = {
        "q": molecule_name, # defining q in search parameter
        "limit": 10
    }

    #since http req mechanism ta same...api r ta noy..eta ke choto kre dicchi in api_client.py

    # again the respone I wish for
    #response = requests.get(
        #BASE_URL,
       # params = params,
       # timeout = 30
   # )

    #response.raise_for_status()

    #return response.json()

    return get_json(BASE_URL, params = params)

if __name__ == "__main__":

    data = fetch_molecules("semaglutide")
    molecules = data.get("molecules", [])
    print ("Number of results:", len(molecules))

    for molecule in molecules:
        print("\n------------------------------")
        print("ChEMBL ID:", molecule.get("molecule_chembl_id", "Unknown"))
        print("Name:", molecule.get("pref_name", "Unknown"))
        print("Molecule type:", molecule.get("molecule_type", "Unknown"))
        print("Maximum phase:", molecule.get("max_phase", "Unknown"))
        print("First approval:", molecule.get("first_approval", "Unknown"))
        print("------------------------------")

        #Flagpoint debugging F1
        # print(type(data))
        # print(data.keys())

        #F2
        # print(molecules[0])

        #Key:
       # Field	Meaning	PharmaSignal use
#molecule_chembl_id	Unique ChEMBL identifier	Drug identification
#pref_name	Preferred molecule name	Display and search
#molecule_type	Type of molecule	Drug classification
#max_phase	Maximum clinical development phase recorded	Development context
#first_approval	First approval year, where available	Historical context
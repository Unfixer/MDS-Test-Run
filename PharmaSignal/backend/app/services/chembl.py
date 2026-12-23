# endpoint pattern
import requests
BASE_URL = "https://www.ebi.ac.uk/chembl/api/data/molecule/search.json"

def fetch_molecules(molecule_name):

    params = {
        "q": molecule_name, # defining q in search parameter
        "limit": 10
    }
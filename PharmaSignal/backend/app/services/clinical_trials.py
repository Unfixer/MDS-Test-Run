# to get real pharma data into here
# first e semaglutide
import requests
BASE_URL = "https://clinicaltrials.gov/api/v2/studies"

def fetch_trials(drug_name):

    # lets define paramaters of what I want


    params = {
        "query.intr": drug_name,
        "pageSize": 10,
        "format": "json" # ei format e chai
    }

    #ebar response config

    response = requests.get(
        BASE_URL,
        params = params,
        timeout = 30 #timeout defined
    )

    response.raise_for_status()

    return response.json()

if __name__ == "__main__": # ektu name mangling lol
    data = fetch_trials("semaglutide")
    studies = data.get("studies", [])

    for study in studies:

        protocol = study.get(
            "protocolSection", {}
        )

        identification = protocol.get(
            "identificationModule", {}
        )

        status = protocol.get(
            "statusModule",{}
        )

        phase = protocol.get(  #parent dictionary is protocol
            "designModule", {}
        )

        sponsor = protocol.get(
            "sponsorCollaboratorsModule", {}
        )

        #print in dict to store in PostGreSQL
        trial_record = {
    "nct_id": identification.get("nctId"),
    "title": identification.get("briefTitle"),
    "status": status.get("overallStatus"),
    "phase": phase.get("phases", []),
    "sponsor": sponsor.get("leadSponsor", {}).get("name")
}

print(trial_record)

        
       # print("\n-----------------------------------")

        #print("NCT ID:", identification.get("nctId", "Unknown"))
        #print("Study Title:", identification.get("briefTitle", "Unknown"))
        #print("Status:", status.get("overallStatus", "Unknown"))
        #print("Phase:", phase.get("phases", ["Not specified"]))
        #print(
        #    "Sponsor:",
        #    sponsor.get("leadSponsor", {}).get("name", "Unknown")
        #)

        #print("-----------------------------------")

#debugging to check - first format:
#import json      print(json.dumps(data["studies"][0], indent=4)) basically actual response inspection
#key chk:
#print(data.keys())
#print(data["studies"][0].keys()) basically inspecting the response schema
#JSON heirarchy -> data dict e studies list e study dict
#JSON dict struct:
#protocol
#│
#├── identificationModule
#│   ├── nctId
#│   └── briefTitle
#│
#├── statusModule
#│   └── overallStatus
#│
#├── designModule
#│   └── phases
#│
#└── sponsorCollaboratorsModule
#    └── leadSponsor
#        └── name 
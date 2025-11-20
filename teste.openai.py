from openai import OpenAI
from dotenv import load_dotenv
import os
import json
from datetime import datetime
import csv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

def resume(prompt):
    response = client.responses.create(
      model = "gpt-4o-mini",
      max_output_tokens = 200,
      input = [{"role" : "system", "content" : "Tu est un expert pour resumer les textes."
               "De maniére structuré, simple, precis"},
              {"role" : "user", "content" : f"Résume le texte suivant:{prompt}"}]
     
     )
    return response.output[0].content[0].text





def sauvgarde_json(prompt, reponse):
    if os.path.exists("historique.json"):
        with open("historique.json", "r") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = [] 

    else:
        data = []

    
    data.append({
        "prompt": prompt,
        "reponse": reponse
    })
    
    
    with open("historique.json", "w") as f:
        json.dump(data, f, indent=4)

      


#def sauvegarde_csv(prompt, reponse):
   #with open("historique.csv", "a", newline="") as f:
      #writer = csv.writer(f)
      #writer.writerow([prompt, reponse, str(datetime.now())])
      



def main():
     prompt = input("qu'elle texte veux tu résumer ? :")
     reponse = resume(prompt)
     sauvgarde_json(prompt, reponse)
     print("\n---Résumé---")
     print(reponse)

  
if __name__ == "__main__":
     main()



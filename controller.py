import time
import requests
from supabase import create_client

# Deine festen Zugangsdaten
URL = "https://rhvswulsykwvumrwsxyw.supabase.co"
KEY = "Sb_publishable_mF35FI-CHx0bpVD286xIeQ_PkEJ6bhQ"

# Verbindung aufbauen
supabase = create_client(URL, KEY)

print("--- AutoHar Controller Online ---")

while True:
    try:
        # Schau in die Tabelle 'Doan-author'
        response = supabase.table("Doan-author").select("*").execute()
        data = response.data

        if data:
            for entry in data:
                hook = entry.get('webhook_url')
                name = entry.get('directory_name')
                row_id = entry.get('id')

                print(f"Sende AutoHar an: {name}")

                # Die Nachricht, die der User bekommt
                payload = {
                    "content": f"🚀 **AutoHar System aktiv**\nDein Verzeichnis: `{name}` ist bereit."
                }
                
                # An den Webhook senden
                requests.post(hook, json=payload)

                # Aus der Liste löschen, damit es nicht endlos sendet
                supabase.table("Doan-author").delete().eq("id", row_id).execute()
        
    except Exception as e:
        print(f"Fehler: {e}")

    # 10 Sekunden warten, dann wieder prüfen
    time.sleep(10)

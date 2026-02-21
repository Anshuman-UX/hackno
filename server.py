from fastapi import FastAPI, Query
import firebase_admin
from firebase_admin import credentials, db
from datetime import datetime

app = FastAPI()

cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    "databaseURL": "https://chemical-tracker-c7f69-default-rtdb.asia-southeast1.firebasedatabase.app/"
})

@app.get("/gps")
def gps(
    device_id: str = Query("node01"),
    lat: float = Query(...),
    lng: float = Query(...),
    speed: float = Query(0.0)
):
    # Save latest
    latest_ref = db.reference(f"/GPS/latest/{device_id}")
    latest_ref.set({
        "lat": lat,
        "lng": lng,
        "speed": speed,
        "ts": datetime.utcnow().isoformat()
    })

    # Save history (optional)
    hist_ref = db.reference(f"/GPS/history/{device_id}").push()
    hist_ref.set({
        "lat": lat,
        "lng": lng,
        "speed": speed,
        "ts": datetime.utcnow().isoformat()
    })

    return {"status": "ok"}
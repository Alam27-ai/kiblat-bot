from fastapi import FastAPI, Request
import math

app = FastAPI()

def hitung_arah_kiblat(lat, lon):
    kaaba_lat = 21.4225
    kaaba_lon = 39.8262
    phi_k = math.radians(kaaba_lat)
    lambda_k = math.radians(kaaba_lon)
    phi = math.radians(lat)
    lambda_u = math.radians(lon)
    delta_lambda = lambda_k - lambda_u
    x = math.sin(delta_lambda)
    y = math.cos(phi) * math.tan(phi_k) - math.sin(phi) * math.cos(delta_lambda)
    arah = (math.degrees(math.atan2(x, y)) + 360) % 360
    return round(arah, 2)

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()
    # Misal kita ambil koordinat dari payload JSON
    lat = float(data.get("latitude", 0))
    lon = float(data.get("longitude", 0))
    arah = hitung_arah_kiblat(lat, lon)
    return {"arah_kiblat": arah}

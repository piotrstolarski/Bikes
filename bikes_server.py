from datetime import datetime, timedelta
from typing import Optional, Dict
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI("Bike Stations REST API (v 0.0.1)")

# MODELE

class BikeStation(BaseModel):
    id: int
    name: str
    lat: float
    lng: float
    bikes_list: list[int] = Field(default_factory=list, alias="bikesList")

    class Config:
        allow_population_by_field_name = True

class Rent(BaseModel):
    rent_id: int
    origin_station_id: int
    destination_station_id: Optional[int] = None
    bike_number: int
    start_time: datetime
    is_active: bool

    def is_update_still_available(self) -> bool:
        return datetime.now() - self.start_time <= timedelta(minutes=10)

class RentCreate(BaseModel):
    origin_station_id: int
    destination_station_id: int
    bike_number: int

class RentUpdate(BaseModel):
    destination_station_id: int

# BAZA DANYCH

bike_stations: Dict[int, BikeStation] = {}
rents: Dict[int, Rent] = {}
highest_id: int = 0

def next_rent_id() -> int:
    global highest_id
    highest_id += 1

    return highest_id

# INICJALIZACJA DANYCH

def seed_data() -> None:
    # Stacja 1
    stat1 = BikeStation(
        id=1, name="Niepodległości", lat=33.33, lng=-9.9, bikesList=[1, 2, 3]
    )

    # Stacja 2
    stat2 = BikeStation(
        id=2, name="Taczaka", lat=11.11, lng=4.8, bikesList=[5, 7, 9]
    )

    # Stacja 3
    stat3 = BikeStation(
        id=3, name="Słowiańska", lat=12.15, lng=7.7, bikesList=[10]
    )

    bike_stations[stat1.id] = stat1
    bike_stations[stat2.id] = stat2
    bike_stations[stat3.id] = stat3

# ENDPOINTY
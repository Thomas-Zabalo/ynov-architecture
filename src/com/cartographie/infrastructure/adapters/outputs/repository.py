from typing import List, Optional
from pathlib import Path
from json import load, dump
from dataclasses import asdict

from ....application.domain.models import Map, Continent, Region, City
from ....application.ports.outputs.persistence import PersistenceFacade


class JsonCartographyAdapter(PersistenceFacade):
    
    def __new__(cls, *args, **kwargs):
        if not hasattr(cls, "__instance"):
            cls.__instance = super(JsonCartographyAdapter, cls).__new__(cls)
        return cls.__instance

    def __init__(self, database_json_file: Path):
        self.__database_json_file: Path = database_json_file 


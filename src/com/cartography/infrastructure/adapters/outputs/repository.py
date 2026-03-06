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
        
    def create_map(self, map_ ):
        data = self.find_all_maps()
        data.append(map_ )
        with open(self.__database_json_file, 'w') as file:
            dump([asdict(map_ ) for map_  in data], file, indent=4)
    
    def find_map_by_id(self, map_id):
        data = self.find_all_maps()
        for map_  in data:
            if map_ .id == map_id:
                return map_ 
        return None
    
    def find_all_maps(self):
        if not self.__database_json_file.exists():
            return []
        with open(self.__database_json_file, 'r') as file:
            try:
                data = load(file)
            except Exception:
                return []
        
        maps_list = []
        for map_data in data:
            map_data["continents"] = [
                Continent(
                    id=cont["id"],
                    name=cont["name"],
                    regions=[
                        Region(
                            id=reg["id"],
                            name=reg["name"],
                            cities=[City(**city) for city in reg.get("cities", [])]
                        )
                        for reg in cont.get("regions", [])
                    ],
                )
                for cont in map_data.get("continents", [])
            ]
            maps_list.append(Map(**map_data))
        return maps_list

    def update_map(self, map_: Map) -> None:
        data = self.find_all_maps()
        for index, m in enumerate(data):
            if m.id == map_.id:
                data[index] = map_
                with open(self.__database_json_file, "w") as file:
                    dump([asdict(m) for m in data], file, indent=4)
                break
    
    def delete_map(self, map_id: str):
        data = self.find_all_maps()
        for index, map_ in enumerate(data):
            if map_.id == map_id:
                del data[index]
                with open(self.__database_json_file, 'w') as file:
                    dump([asdict(m) for m in data], file, indent=4)
                break


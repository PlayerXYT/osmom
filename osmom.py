#!/bin/env python

import json, os

def ask(q: str) -> bool:
    while (s := input(q).strip()) != 'y' and s != 'n': pass
    return s == 'y'

os.chdir(os.path.dirname(os.path.abspath(__file__)))

if not os.path.isfile("./route.geojson"):
    print("\033[1;91mError:\033[22m No file found!")
    print("\033[0;3;90mThe file should be called \033[4mroute.geojson\033[24m and should be in the same directory\033[0m")
    exit(1)

if os.path.isfile("./route-updated.geojson"):
    if not ask("\033[1;93mWarning:\033[22m Updated route file already exists, overwrite? \033[0;3;90m(y/n)\033[0m "):
        exit(1)

print("\033[1;33mLoading,\033[22m do not interrupt\033[0m")

with open("./route.geojson", "r") as f:
    j = json.load(f)
    j["type"] = "FeatureCollection"
    del j["properties"]
    j["features"] = [{"type":"Feature","geometry":j["geometry"]}]
    del j["geometry"]
    with open("./route-updated.geojson", "w") as fn:
        json.dump(j, fn)

print("\033[1;92mSuccess!\033[22m Created route-updated.geojson. This file can now be imported into OrganicMaps\033[0m")

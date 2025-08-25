import py3Dmol
import requests
import subprocess

pdb_id = "1AST"
pdb_url = f"https://files.rcsb.org/download/{pdb_id}.pdb"
pdb_str = requests.get(pdb_url).text

view = py3Dmol.view(width=1200, height=800)
view.addModel(pdb_str, "pdb")
view.setStyle({})
view.addStyle({"cartoon": {"color": "lightblue"}})
view.addStyle({"resi": 149, "resn": "TYR"}, {"stick": {"color": "orange"}})
for res in [92, 96, 102]:
    view.addStyle({"resi": res, "resn": "HIS"}, {"stick": {"color": "magenta"}})
view.addStyle({"resi": 93, "resn": "GLU"}, {"stick": {"color": "cyan"}})
view.addStyle({"resn": "ZN"}, {"sphere": {}})
view.zoomTo()

with open('astacin_view.html', 'w') as f:
    f.write(view._make_html())
print("Open astacin_view.html in your browser to view the structure.")

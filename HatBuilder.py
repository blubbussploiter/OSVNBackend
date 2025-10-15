import json
import os

template = {
  "Id": None,
  "Name": None,
  "Ingame": None,
  "Price": None,
    "offsale": None,
  "Description": None,
  "Mesh": None,
  "Texture": None,
  "Attachment": [0,0,0],
  "Scale": [0,0,0],
  "File": None,
  "Render": None,
  "Thumbnail": None
}

def get_new_id():
   id = 0
   list = os.listdir("D:\\07Catalog\\hats")
   for f in list:
     if os.path.isfile(os.path.join("D:\\07Catalog\\hats", f)):
       id+=1
   return id+1

def read_folder(folder_path, out):

    list = os.listdir(folder_path)

    id = get_new_id()
    print("New hat id: ", id)
    name = os.path.basename(folder_path)

    render = os.path.join(folder_path, "render.rbxm")
    file = os.path.join(folder_path, f"{name}.rbxm")
    texture = os.path.join(folder_path, f"{name}.png")
    mesh = os.path.join(folder_path, f"{name}.mesh")
    thumbnail = os.path.join(folder_path, "Thumbnail.png")

    out["Id"] = id

    if os.path.isfile(render):
      out["Render"] = render
    if os.path.isfile(name):
      out["Name"] = name
    if os.path.isfile(file):
      out["File"] = file
    if os.path.isfile(thumbnail):
      out["Thumbnail"] = thumbnail
    if os.path.isfile(texture):
      out["Texture"] = texture
    if os.path.isfile(mesh):
      out["Mesh"] = mesh

    if not os.path.isfile(render):
      print("No render file")
    if not os.path.isfile(name):
      print("No name")
    if not os.path.isfile(file):
      print("No file")
    if not os.path.isfile(thumbnail):
      print("No thumbnail")
    if not os.path.isfile(texture):
      print("No texture")
    if not os.path.isfile(mesh):
      print("No mesh")

clone = template

fname = input("Input a new hat_folder name: ")
read_folder(f"D:\\07Catalog\\hats\\{fname}", clone)
name = input("Input a new hat name: ")
clone["Name"] = name
desc = input("Input a new hat description: ")
clone["Description"] = desc
price = input("Input a new hat price: ")
clone["Price"] = int(price)
ingame = input("Input the hat's model name: ")
clone["Ingame"] = ingame
offsale = input("Offsale? : ")
clone["offsale"] = bool(offsale)

## write out the file

handle = open(f"D:\\07Catalog\\hats\\{fname}.txt", "w")
handle.write(json.dumps(clone))
handle.close()
import io
import os
import zipfile
import winreg

try:
    import requests
except:
    print("Unable to import module requests! Please install it!")

BASE_URL = "http://oten.blandosvn.uk/content/launcher-info.txt"
CONTENT = requests.get(BASE_URL).text

def set_reg(name, value, REG_PATH):
    try:
        winreg.CreateKey(winreg.HKEY_CURRENT_USER, REG_PATH)
        registry_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, REG_PATH, 0,
                                       winreg.KEY_WRITE)
        winreg.SetValueEx(registry_key, name, 0, winreg.REG_SZ, value)
        winreg.CloseKey(registry_key)
        return True
    except WindowsError:
        return False

def get_reg(name, REG_PATH):
    try:
        registry_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, REG_PATH, 0,
                                       winreg.KEY_READ)
        value, regtype = winreg.QueryValueEx(registry_key, name)
        winreg.CloseKey(registry_key)
        return value
    except WindowsError:
        return None

def get_byte_type(b):
    if b/1024/1024 > 1024/1024:
        return round(float(b/1024/1024),1), "mb"
    if b > 1024:
        return round(float(b / 1024),1), "kb"
    else:
        return b, "bytes"

def download(f):
    content = requests.get(f, stream=True)
    total = io.BytesIO()

    sz = 0
    totalsz = round(float(content.headers["Content-Length"]), 1)

    for chunk in content.iter_content(chunk_size=1024):
        sz += 1024
        prc = (get_byte_type(sz)[0] / get_byte_type(totalsz)[0]) * 100
        print(f"Downloading... {get_byte_type(sz)[0]} {get_byte_type(sz)[1]} out of {get_byte_type(totalsz)[0]} {get_byte_type(totalsz)[1]} [{prc}]%")
        print("#" * int(sz / 1024 / 256))
        total.write(chunk)

    total.seek(0)
    return total

if not CONTENT:
    print("Unable to install OSVN! The BASE_URL returned nothing!")
    exit(1)
else:
    print(f"Got CONTENT, len {len(CONTENT)}")

base = os.path.splitext(os.path.basename(CONTENT))[0]

print("Downloading content...")
file = download(CONTENT)

print("Done downloading content")
print("Preparing installation...")

## Save the byte stream

appdata = os.getenv("appdata")
if not appdata:
    print("Unable to install OSVN! No %appdata% variable found!")
    exit(1)

filename = f"{appdata}\\osvn_temp_file.zip"
target = f"{appdata}\\OTEN"

f = open(filename, "wb")
f.write(file.read())
f.close()
file.seek(0)

if not zipfile.is_zipfile(filename):
    print(f"{filename} is not a zipfile!")
    exit(1)

zip = zipfile.ZipFile(filename, "r")
try:
    zip.extractall(target)
except:
    print("Failed to extract file!")

print("Extracted OSVN!")
print("OSVN SET_PATH:", base)

print("Registering keys...")

try:
    set_reg("", "URL:OTEN launcher", "SOFTWARE\\Classes\\OTEN")
    set_reg("URL Protocol", "", "SOFTWARE\\Classes\\OTEN")
    set_reg("", "", "SOFTWARE\\Classes\\OTEN\\DefaultIcon")
    set_reg("", f"""{target}\\{base}\\2010Launcher-Cool.exe "%1" """, "SOFTWARE\\Classes\\OTEN\\Shell\\Open\\Command")
except:
    print("Failed to register keys!")
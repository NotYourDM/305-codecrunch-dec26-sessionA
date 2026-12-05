from pathlib import Path

def log(data : str, filename : str = "log", filetype : str = "txt") -> None:
    path = Path(filename+"."+filetype)
    parent = path.parent
    counter = 1
    while path.exists():
        counter += 1
        path = parent / f"{filename}{counter}.{filetype}"
    
    print("Logging to: "+str(path))
    with open(path, 'w') as file:
        file.write(data)
import os
import hashlib
from collections import defaultdict

def calculate_file_hash(filepath):
    """Calculeaza hash-ul MD5 al unui fisier"""

    hash_md5 = hashlib.md5()
    chunk_size = 4096

    try:
        with open(filepath, "rb") as f:
            while True:
                chunk = f.read(chunk_size)
                if not chunk:
                    break
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except Exception as e:
        print(f"Eroare la citirea fisierului {filepath} : {e}")
        return None 
    

def find_duplicates(folder_path):
    """Gaseste toate fisierele duplicate dintr-un folder"""

    file_hashes = defaultdict(list)

    for (root, directories, files) in os.walk(folder_path):
        for filename in files:
            filepath = os.path.join(root, filename)
            file_hash = calculate_file_hash(filepath)

            if file_hash:
                relative_path = os.path.relpath(filepath, folder_path)
                file_hashes[file_hash].append(relative_path)
    
    duplicates = {hash_value: paths for hash_value, paths in file_hashes.items() if len(paths) > 1}
    return duplicates

def delete_files(folder_path, files_to_delete):
    """Sterge fisierele specificate"""

    for file in files_to_delete:
        filepath = os.path.join(folder_path, file)
        try:
            os.remove(filepath)
            print(f"Fisierul {file} a fost sters.")
        except Exception as e:
            print(f"Eroare la stergerea fisierului {file} : {e}")

def main():
    folder_path = input("Introduceti calea catre folderul de scanat: ").strip()
    if not os.path.isdir(folder_path):
        print("Eroare: Calea specificata nu este un folder valid.")
        return
    print(f"\nCautare duplicate in folderul: {folder_path}\n")

    duplicates = find_duplicates(folder_path)

    if not duplicates:
        print("Nu au fost gasite duplicate")
        return 
    
    for hash_val, files in duplicates.items():
        print("Fisierele urmatoare sunt identice:")
        for idx, file in enumerate(files):
            print(f"{idx+1}. \\{file}")
        # Solicita decizia utilizatorului
        while True:
            try:
                choice = input(f"Va rugam selecteaza fisierul pe care vrei sa il pastrezi [1..{len(files)}] (sau 0 pt a omite) ").strip()
                choice = int(choice)
                if choice == 0:
                    print("Grupul de duplicate a fost omis")
                    break
                elif 1 <= choice <= len(files):
                    files_to_delete = [f for idx, f in enumerate(files, 1) if idx != choice]
                    delete_files(folder_path, files_to_delete)
                    print(f"Fisierul pastrat: \\{files[choice-1]}\n")
                    break
                else:
                    print(f"Va rugam sa introduceti un numar intre 1 si {len(files)} (sau 0 pt a omite)")
            except ValueError:
                print("Va rugam introducti un numar valid")
            except KeyboardInterrupt:
                print("\n\nOperatiune anulata de utilizator.")
                return
        print("Procesare finalizata.\n")
    


if __name__ == "__main__":
    main()
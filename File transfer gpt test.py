import os
import sys
import shutil

def automation():
    
    sf = input("Source Folfer: ")
    
    df = input("Destination Folfer: ")
    
    ext = input("extension: ")
    
    for file in os.listdir(sf):
        if file.endswith(ext):
            shutil.move(os.path.join(sf, file), os.path.join(df, file))
            
    print("""
    ok done
    
    """)
    
    

def ya():
    pop = input("Transfer more? ('yes', or 'no')")
    
    if pop == "yes":
        main()
    if pop == "no":
        print("""
        Thanks for Transfering""")
        sys.exit()
    else:
        print("""
        try again
        """)
        return ya()

def main():
    automation()
    ya()

main()
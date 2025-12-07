import socket 
import sys

def whois(domain:str):
    s = socket.socket(socket.AF_INET, #uses socket.socket for the 1st it's address family internet, and 2nd SOCK_STREAM is for sending a TCP socket type
    socket.SOCK_STREAM)
    s.connect(("whois.iana.org", 43)) #website, and port number 43
    s.send(f"{domain}\r\n".encode())  #sends a request to domain which is not knowen yet and encodes it as a byte of strings
    response = s.recv(4096).decode()  # recevices a response from the who is server, and 4096 is the buffer ,and what's received is decoded into a readable string
    s.close()                         # closes socket
    return response
def yesrno():
    pop = input("Continue (y/n): ")
    if pop == "y":
        main()
    elif pop == "n":
        print(" ")
        print("Bye")
        sys.exit()
    else:
        print("only y or n")
        yesrno()
        
def main():
    while True:
        print(whois(input("Enter Domain: ")))
        print(" ")
        yesrno()


main()
        
    
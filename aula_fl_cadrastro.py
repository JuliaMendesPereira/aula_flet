import flet as float

idade=18
try:
    
    while idade>=0:
    
     nome=input("qual o nome do usuario")
     email=str(input("qual o email do usuario")) 
     idade=int(input("qual é a idade do usuario"))

     
    
    
    if idade>=18:
        print(f"maior de idade")
        
        arquivo=open("cadrastro.txt", "a")
        arquivo.write(nome+"|" + email + idade + "\n")
        arquivo.close() 

    elif idade<=18:
       print(f"menor de idade")
   
  
except :
    print("caso digite simbolos ou letra na idade:erro")

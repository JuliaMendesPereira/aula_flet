import flet as ft

numero=int(input("qual o numero"))
começo=int(input("aonde começo"))
fim=int(input("aonde acaba"))


while começo <=fim:
    print(f"{começo} x {numero} = {começo*numero}")
    começo+=1
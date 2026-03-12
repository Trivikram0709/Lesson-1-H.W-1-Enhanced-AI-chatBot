print("Welcome to S.E.R.A!")
name=input("What's name:")
print(f"That's a unique name,{name}!")
print("How was your day today?")
print("Good or Bad?")
print("Awesome or Depressing")
print("NOOO, Lemme guess")
mood=input().lower()
if mood=="good":
     place=input("where did you go?: ")
     print("COOL!, have a good day!")
elif mood=="bad":
    print("ho why!")
    reason=input("why was your day soo bad?:")
    print("ouch, fine leave it buddy")
elif mood=="awesome":
    print("Greatt day then!!")
    reasonb=input("what did your do?:")
    print("Awesome buddy")
elif mood==("depressing"):
  
    print("why!??")
    reasona=input("Is everything alright?:")
    print("dont worry thing will be fine")
else:
    print("Can't you choose any on of the above")
print(f"Nice To Talk To You {name}") 
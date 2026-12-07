guest_list=["raja","arun","sakthi"]
guest_list[0]="rajaram"
guest_list.insert(0,"kumar")
guest_list.insert(1,"ram")
guest_list.append("saran")
print(guest_list)

print(" that you can invite only two people for dinner ")

print("\nhello, " +guest_list[5]+ ' you’re sorry you can’t invite them to dinner ')

guest_list.pop()
print(guest_list)

print("\nhello, " +guest_list[4]+ ' you’re sorry you can’t invite them to dinner ')
guest_list.pop()
print(guest_list)
print("\nhello, " +guest_list[3]+ ' you’re sorry you can’t invite them to dinner ')

guest_list.pop()
print(guest_list)
print("\nhello, " +guest_list[2]+ ' you’re sorry you can’t invite them to dinner ')

guest_list.pop()
print(guest_list)

print("\nhello, "+guest_list[0]+" we have found a bigger dinner table")
print("\nhello, "+guest_list[1]+" we have found a bigger dinner table")

del guest_list[1]
print(guest_list)

del guest_list[0]
print(guest_list)





##1
items = [3,5,7,9,11,13]
removed = items.pop(4)

items.insert(1,removed)
items.append(removed)

print(items)


##2
first_set = {23, 42, 65, 57, 78, 83, 29}
second_set = {57, 83, 29, 67, 73, 43, 48}

common = first_set.intersection(second_set)
if common:
    print(f"Common elements: {common}")

    first_set = first_set - common
    print(f"Updated first_set: {first_set}")
else:
    print("No common elements")


##3
first_set = {27, 43, 34}
second_set = {34, 93, 22, 27, 43, 53, 48}

if first_set.issubset(second_set):
    print("first_set is subset of second set")
    first_set.clear()
else:
    print("first_set is not a subset of second_set")

print(f"first_set: {first_set}")
print(f"second_set: {second_set}")


##4
month = {
    'jan':47, 
    'feb':52, 
    'march':47, 
    'april':44, 
    'may':52,
    'june':53, 
    'july':54, 
    'aug':44, 
    'sept':54
}

month_list = list(set(month.values()))
print(month_list)


##5
sample_list = [87, 45, 41, 65, 94, 41, 99, 94]

duplicate = list(set(sample_list))
sample_tuple = tuple(duplicate)

print(f"Tuple: {sample_tuple}")
print("Minimum:", min(sample_tuple))
print("Maximun:", max(sample_tuple))


##6
club_A = {"ram", "hari", "shyam"}
club_B = {"ram", "gita", "hari"}

common_members = club_A.intersection(club_B)

if common_members:
    print(f"The following members exist in both groups: {common_members}")

else:
    print("No overlapping members found between groups")


##7
required_tasks = {"Email", "Report", "Meeting"}
completed_tasks = {"Email", "Report"}

if required_tasks.issubset(completed_tasks):
    print("All tasks done")

else:
    print("Some tasks pending")
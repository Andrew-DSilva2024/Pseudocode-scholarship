def print_names(people):
    person = len(people)
    name = 0
    while person != 0 & name != person:
        surnames = 0
        names = len(people[name])
        to_print = ""

        while surnames != names:
            to_print += str(people[name][surnames]) + " "
            surnames += 1
        print(to_print)
        person -= 1
        name += 1
        

def run_length_encode(data):
    occurence = {}
    for name in data:
        i = 0
        total = 0
        while i != len(data):
            if data[i] == name:
                total += 1
            i += 1
        occurence[name] = total
    print(occurence)

def find_missing_sock():
    socks = ()
    num_socks = {}
    for i in range(7):
        sock = input("Sock: ")
        socks.append(sock)
        i = 0
        total = 0
        for sock in socks:
            if socks[i] == sock:
                total += 1
            i += 1
        num_socks[sock] = total
    for sock in num_socks:
        if num_socks[sock] % 2 != 0:
            print(sock)
    
#main
#print_names([["John", "Smith"],["Harry", "Keyes"], ["Jane", "Doe"], ["Angus"]])
#run_length_encode((10,20,30,40,40,40))
find_missing_sock()
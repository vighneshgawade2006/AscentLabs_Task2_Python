songs = ["Blinding Lights", "tere sang", "Humnava mere", "har pal", "Hanuman chalisa"]
while True:
    print("My playlist ")
    print("1. Add a song")
    print("2. remove a song")
    print("3. shuffle ")
    print("4. sort A-Z")
    print("5. Longest song name")
    print("6. Exit")
    opt = input("Pick an option:")
    if opt == "1":
        s = input("song name: ")
        songs.append(s)
        print("Added.")
    elif opt == "2":
       s = input("which song to remove? ")
       if s in songs:
          songs.remove(s)
          print("Removed")
       else:
          print("that song is not in the list")

    elif opt == "3":
     random.shuffle(songs)
     print("shuffled:", songs)
        
    elif opt == "4":
        songs.sort()
        print("sorted;",songs)

    elif opt == "5":
       if len(songs) == 0:
         print("NO songs yet.")
       else:
        longest = songs[0]
       for s in songs:
            if len(s) > len(longest):
               longest = s
            print("Longest title is:", longest)

    elif opt == "6":
         print ("Goodbye")
       break
    else:
       print("invalid option. Try again")
   
         
    

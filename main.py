your_library=[]
wishlist=[] 

book_have=input("Enter a name of a book you own : ").lower()
your_library.append(book_have)
another_book=input("Enter the name of another book you own (or press'Enter'to skip) :").lower()
if another_book :
    your_library.append(another_book)
    print(" Your library has ", your_library)
else:
    print("your library have: ")
    print(your_library)
book_wish=input("Enter the name of a book you wish to have in the future :").lower()
wishlist.append(book_wish)
another_wish=input("Enter the name of another book you wish to have(or press 'Enter' to skip) : ").lower()
if another_wish:
    wishlist.append(another_wish)
    print("your wishlist :",wishlist)
else:
    print("your wishlist have: ")
    print(wishlist)
wishlist_have=input("Enter the name of a book from your wishlist that you've acquired (or press 'Enter' to skip): ").lower()
if wishlist_have:
    your_library.append(wishlist_have)
    print("Updated library : ",your_library)
    if wishlist_have in wishlist:
        wishlist.remove(wishlist_have)
        print("Updated wishlist :",wishlist)
else:
    print("library : ",your_library)
    print("wishlist :",wishlist)

library_donate=input("Enter the name of a book from your library you wish to donate (or press 'Enter' to skip): ").lower()
if library_donate in your_library:
    your_library.remove(library_donate)
    print("Final library after donations: ", your_library)
else:
    print("Your library : ",your_library)

def all_unique(s):
    unique_str = ""
    for u in s:
        if not u in unique_str:
            unique_str += u
    
    if unique_str == s:
        print("True")
    else:
        print("False")


all_unique("abc")
all_unique("aA")
all_unique("QwErTy123!@")
all_unique("~!@#$%^&*()_+")
all_unique("hello")
all_unique("freeCodeCamp")
all_unique("!@#*$%^&*()aA")
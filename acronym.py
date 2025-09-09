def build_acronym(s):

    removestr = ["a", "for", "an", "and", "by", "of"]
    acronym = ""
    new_string = s
    for re in removestr:
        for index, st in enumerate(new_string.split()):
            # print(st)
            if index !=0 and re == st.lower():
                # print(re)
                new_string = new_string.replace(re,"")
                # acronym += st[0]
    # print(new_string)
    for i in new_string.split():
        acronym += i[0]
    print(acronym.upper())    

build_acronym("Search Engine Optimization")
build_acronym("Frequently Asked Questions")
build_acronym("National Aeronautics and Space Administration")
build_acronym("Federal Bureau of Investigation")
build_acronym("For your information")
build_acronym("By the way")
build_acronym("An unstoppable herd of waddling penguins overtakes the icy mountains and sings happily")

# AUHWPOTIMSH
# AUHWPOTIMASH
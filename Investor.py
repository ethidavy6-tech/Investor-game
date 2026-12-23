investors = [{"name":"Jacob",
              "portifolio":["Owns stock worht 500m$ split in between Apple google and nvidia vetran investor"]},
             {"name":"Adam",
              "portifolio":["Owns stock worth 10m 80 percent in nvidia new investor"]},
             {"name":"Jason",
             "portifolio":["Owns stock split between over 100 companies worth 1 billion"]}]
print(investors)
choice = input("Enter the name: ")
for i in investors:
    if choice in i["name"]:

        portifolio = i["portifolio"]
        print(portifolio)
